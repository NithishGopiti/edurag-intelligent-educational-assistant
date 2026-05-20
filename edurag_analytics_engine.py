import pandas as pd

def generate_analytics(records):

    dataframe = pd.DataFrame(records)

    analytics = dataframe.groupby(
        "topic_name"
    ).size().reset_index(name="total_queries")

    analytics.to_csv(
        "edurag_analytics.csv",
        index=False
    )

    return analytics
