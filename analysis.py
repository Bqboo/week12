import pandas as pd


def 정제(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # 점수가 결측값이거나 빈 문자열인 행을 삭제한다.
    has_score = df["점수"].notna() & df["점수"].astype("string").str.strip().ne("")
    df = df[has_score].copy()
    print(f"점수 결측 행 삭제 후: {len(df)}행")

    # 모든 열의 값이 같은 중복 행을 삭제한다.
    df = df.drop_duplicates().copy()
    print(f"중복 행 삭제 후: {len(df)}행")

    # 반과 과목 값의 앞뒤 공백을 제거한다.
    df["반"] = df["반"].str.strip()
    df["과목"] = df["과목"].str.strip()
    print(f"반·과목 공백 제거 후: {len(df)}행")

    # 점수가 0~100 범위를 벗어난 행을 삭제한다.
    df = df[df["점수"].between(0, 100)].copy()
    print(f"점수 범위 필터링 후: {len(df)}행")

    return df


def 반별평균(df: pd.DataFrame) -> pd.Series:
    요약 = df.groupby("반")["점수"].agg(["count", "mean", "median", "max"]).round(2)
    요약.columns = ["개수", "평균", "중앙값", "최댓값"]
    print(요약)
    return 요약["평균"]


df = pd.read_csv("scores_2026.csv")
df = 정제(df)

print(sorted(df["반"].dropna().unique()))
print(sorted(df["과목"].dropna().unique()))



print(df.groupby("반")["점수"].mean())

print(df.groupby(["과목", "반"])["점수"].mean())

반별평균(df)

print(df.groupby("반")["점수"].sum().sum())
print(df["점수"].sum())


print(df.groupby("반")["점수"].count().sum())
print(len(df))

print(df[(df["반"] == "1반") & (df["과목"] == "수학")]["점수"])


