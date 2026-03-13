#!/usr/bin/env python3
import argparse
import pandas as pd

def preprocess(df):
    # простая предобработка: удалить NaN, привести типы, добавить столбец мощности
    df = df.dropna()
    df['power'] = df['voltage'] * df['current']
    return df

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--out", default="processed.csv")
    args = p.parse_args()

    df = pd.read_csv(args.input)
    df = preprocess(df)
    df.to_csv(args.out, index=False)
    print(f"Saved processed data to {args.out}")
    print("Summary:")
    print(df.describe().round(4))

if __name__ == "__main__":
    main()