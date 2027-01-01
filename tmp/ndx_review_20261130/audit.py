from pathlib import Path
import sys, json, hashlib, importlib.metadata
import numpy as np
import pandas as pd

ROOT=Path.cwd()/"nasdaq100"
sys.path.insert(0,str(ROOT))
from src.data import load_data, check_data
from src.features import build_dataset, FEATURE_COLUMNS
from src.models import classification_metrics
from src.backtest import backtest,strategy_metrics
from main import read_config,provenance

OUT=Path.cwd()/"tmp/ndx_review_20261130"
config=read_config(ROOT/"config.json")
raw=load_data(ROOT/"data/raw/ndx_daily.csv")
dataset=build_dataset(raw)
manifest=json.loads((ROOT/"results/manifest_all.json").read_text())
origin=provenance(ROOT/"data/raw/ndx_daily.csv",config)
report={"original_fingerprint_matches":origin["experiment_fingerprint"]==manifest["experiment_fingerprint"],
"original_data_hash_matches":origin["data_sha256"]==manifest["data_sha256"],
"source_hashes_match":origin["source_sha256"]==manifest["source_sha256"],
"installed_versions":origin["versions"],
"original_versions_match":origin["versions"]==manifest["versions"],
"data_quality":check_data(raw),"features":FEATURE_COLUMNS,"comparisons":[]}
for source in (ROOT/"results").rglob("*.csv"):
    target=OUT/"reproduced"/source.relative_to(ROOT/"results")
    if target.exists():
        a=pd.read_csv(source); b=pd.read_csv(target)
        try:
            pd.testing.assert_frame_equal(a,b,check_exact=True)
            result="identical"
        except AssertionError:
            try:
                pd.testing.assert_frame_equal(a,b,check_exact=False,rtol=1e-10,atol=1e-12)
                result="within_numeric_tolerance"
            except AssertionError as exc:
                result="DIFFERENT: "+str(exc)[:300]
        report["comparisons"].append({"path":str(source.relative_to(ROOT/"results")),"result":result})

report["models"]={}
for name in ["random_forest","xgboost","majority"]:
    pred=pd.read_csv(ROOT/f"results/test/predictions_{name}.csv",index_col=0)
    pred.index=pd.to_datetime(pred.index)
    for col in ["label_date","execution_date","exit_date","fit_date","train_last_feature_date","train_last_label_date"]:
        pred[col]=pd.to_datetime(pred[col])
    scores=classification_metrics(pred)
    # Rebuild targets and future execution directly from the raw CSV.
    i=raw.index.get_indexer(pred.index)
    np.testing.assert_array_equal(pred.target,(raw.Close.iloc[i+1].to_numpy()>raw.Close.iloc[i].to_numpy()).astype(int))
    valid=(i+2)<len(raw)
    np.testing.assert_allclose(pred.execution_return.iloc[np.flatnonzero(valid)],raw.Open.iloc[i[valid]+2].to_numpy()/raw.Open.iloc[i[valid]+1].to_numpy()-1,rtol=0,atol=1e-14)
    assert (pred.train_last_label_date<=pred.fit_date).all()
    assert (pred.train_last_feature_date<pred.fit_date).all()
    assert (pred.fit_date<=pred.index).all()
    fits=pred.groupby("fit_date").first()[["train_rows","train_last_feature_date","train_last_label_date"]].reset_index()
    row={"metrics":scores,"predicted_positive_fraction":float((pred.score>=0.5).mean()),
    "score_min":float(pred.score.min()),"score_max":float(pred.score.max()),"score_mean":float(pred.score.mean()),
    "label_execution_sign_agreement":float(((pred.execution_return[valid]>0).astype(int)==pred.target[valid]).mean()),
    "label_execution_return_correlation":float(pred.target_return[valid].corr(pred.execution_return[valid])),
    "fits":fits.astype(str).to_dict("records")}
    if name!="majority":
        ledger=backtest(pred,config["cost_per_side"],config["initial_capital"],config["threshold"])
        saved=pd.read_csv(ROOT/f"results/test/ledger_{name}.csv",index_col=0)
        np.testing.assert_allclose(ledger.equity,saved.equity,rtol=1e-12)
        # Recompute the position costs and compound capital independently.
        pos=(pred.loc[ledger.index,"score"].to_numpy()>=.5).astype(int)
        returns=pred.loc[ledger.index,"execution_return"].to_numpy()
        net=pos*returns-config["cost_per_side"]*np.abs(np.diff(np.r_[0,pos]))
        if pos[-1]:net[-1]=(1+net[-1])*(1-config["cost_per_side"])-1
        equity=config["initial_capital"]*np.cumprod(1+net)
        np.testing.assert_allclose(equity,saved.equity,rtol=1e-12)
        row["metrics_recomputed"]=strategy_metrics(ledger)
    report["models"][name]=row

report["annual_strategies"]=[]
report["after_2022"]=[]
for name in ["random_forest","xgboost","buy_and_hold","cash"]:
    ledger=pd.read_csv(ROOT/f"results/test/ledger_{name}.csv",index_col=0)
    ledger["execution_date"]=pd.to_datetime(ledger.execution_date)
    ledger["exit_date"]=pd.to_datetime(ledger.exit_date)
    for year,g in ledger.groupby(ledger.exit_date.dt.year):
        report["annual_strategies"].append({"strategy":name,"year":int(year),"periods":len(g),
        "return":float(np.prod(1+g.net_return)-1),"exposure":float(g.position.mean())})
    g=ledger.loc[ledger.exit_date.dt.year>=2023]
    report["after_2022"].append({"strategy":name,"return":float(np.prod(1+g.net_return)-1)})
    peak=np.maximum.accumulate(np.r_[10000,ledger.equity.to_numpy()])[1:]
    dd=1-ledger.equity.to_numpy()/peak
    k=int(np.argmax(dd)); peakval=peak[k]
    prev=np.r_[10000,ledger.equity.to_numpy()[:k+1]]
    pk=int(np.flatnonzero(np.isclose(prev,peakval,rtol=1e-12))[-1])
    report.setdefault("drawdown_dates",[]).append({"strategy":name,"max_dd":float(dd[k]),
    "trough_date":str(ledger.exit_date.iloc[k].date()),"peak_date":str(ledger.execution_date.iloc[0].date() if pk==0 else ledger.exit_date.iloc[pk-1].date())})

from src.analysis import calculate_returns
series=calculate_returns(raw).Log_Return.dropna()
report["log_return_annualized_std"]=float(series.std(ddof=1)*np.sqrt(252))
report["data_columns"]=list(raw.columns)
report["adj_close_max_difference"]=float((raw.Close-raw["Adj Close"]).abs().max())
# Causality: truncating the raw series leaves all past model features unchanged.
cut=raw.index[4000]
pd.testing.assert_frame_equal(build_dataset(raw.loc[:cut])[FEATURE_COLUMNS],dataset.loc[:cut,FEATURE_COLUMNS])
report["feature_prefix_invariance_verified"]=True
# Grouped annual return table is descriptive and has no tuning role.
pd.DataFrame(report["annual_strategies"]).to_csv(OUT/"annual_strategy_review.csv",index=False)
(OUT/"audit_results.json").write_text(json.dumps(report,ensure_ascii=False,indent=2,default=str),encoding="utf-8")
print(json.dumps(report,ensure_ascii=False,indent=2,default=str))

