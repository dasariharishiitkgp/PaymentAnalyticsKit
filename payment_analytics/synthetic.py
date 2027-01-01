import argparse
from pathlib import Path
import random
import pandas as pd

COLUMNS = ['intent_id','attempt','amount_minor','channel','approved','decline_reason']

def generate(count=1000, seed=42):
    if count < 0:
        raise ValueError('count must be nonnegative')
    rng = random.Random(seed)
    rows = []
    for i in range(count):
        amount = rng.randint(100, 50000)
        channel = rng.choice(['web','app','recurring'])
        for attempt in range(1,4):
            approved = rng.random() < (0.82 if attempt == 1 else 0.45)
            reason = '' if approved else rng.choice(['insufficient_funds','issuer_unavailable','do_not_honor','invalid_details'])
            rows.append((f'intent_{i:06d}',attempt,amount,channel,approved,reason))
            if approved or reason == 'invalid_details' or rng.random() < 0.35:
                break
    return pd.DataFrame(rows, columns=COLUMNS)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--count',type=int,default=1000)
    parser.add_argument('--seed',type=int,default=42)
    parser.add_argument('--output',default='data/synthetic.csv')
    args = parser.parse_args()
    path = Path(args.output)
    path.parent.mkdir(parents=True,exist_ok=True)
    generate(args.count,args.seed).to_csv(path,index=False)

if __name__ == '__main__':
    main()
