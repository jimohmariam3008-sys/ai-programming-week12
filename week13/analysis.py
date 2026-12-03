def 정제(df):
    정제_df = df.copy()

    # 점수가 비어 있는 행을 삭제한다.
    정제_df = 정제_df.dropna(subset=["점수"])
    print(f"점수 결측 행 삭제 후: {len(정제_df)}행")

    # 모든 열이 같은 중복 행을 삭제한다.
    정제_df = 정제_df.drop_duplicates()
    print(f"중복 행 삭제 후: {len(정제_df)}행")

    # 반과 과목의 앞뒤 공백을 제거한다.
    정제_df["반"] = 정제_df["반"].str.strip()
    정제_df["과목"] = 정제_df["과목"].str.strip()
    print(f"공백 제거 후: {len(정제_df)}행")

    # 점수가 0~100 범위를 벗어난 행을 삭제한다.
    정제_df = 정제_df[정제_df["점수"].between(0, 100)]
    print(f"점수 범위 정제 후: {len(정제_df)}행")

    return 정제_df


def 반별평균(df):
    return df.groupby("반")["점수"].agg(
        ["count", "mean", "median", "max"]
    ).round(2)
