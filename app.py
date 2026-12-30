"""SIP Risk Explainer - educational, synthetic data only. Not investment advice."""
import argparse, math, random, statistics

def simulate(monthly=5000, months=60, mu=0.008, sigma=0.04, seed=42, paths=1000):
    rng=random.Random(seed); finals=[]
    for _ in range(paths):
        v=0.0
        for _ in range(months):
            v=(v+monthly)*(1+rng.gauss(mu,sigma))
        finals.append(v)
    finals.sort()
    return {"invested":monthly*months,"p10":finals[int(.1*paths)],"median":statistics.median(finals),"p90":finals[int(.9*paths)],"prob_below_invested":sum(f<monthly*months for f in finals)/paths}

def baseline(monthly=5000, months=60, mu=0.008):
    v=0.0
    for _ in range(months): v=(v+monthly)*(1+mu)
    return v

if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--monthly",type=float,default=5000); p.add_argument("--months",type=int,default=60); p.add_argument("--risk",choices=["low","medium","high"],default="medium")
    a=p.parse_args(); sigma={"low":0.02,"medium":0.04,"high":0.07}[a.risk]
    r=simulate(a.monthly,a.months,sigma=sigma); b=baseline(a.monthly,a.months)
    print("EDUCATIONAL ONLY - synthetic simulation, not a prediction or advice")
    print(f"Invested: {r['invested']:,.0f}")
    print(f"Baseline (fixed return, ignores risk): {b:,.0f}")
    print(f"Simulated median: {r['median']:,.0f} | 10th pct: {r['p10']:,.0f} | 90th pct: {r['p90']:,.0f}")
    print(f"Share of simulations ending below invested: {r['prob_below_invested']:.1%}")
    print("Limitation: normal-distribution returns, no fees/taxes/inflation, past/synthetic data cannot predict future.")
