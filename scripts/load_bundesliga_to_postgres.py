import json
import os
from pathlib import Path
from urllib.parse import quote_plus

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine


RAW_FILE = Path("data/raw/bundesliga_matches_2025.json")


def get_final_score(match_results):
    """
    Extract final score from matchResults.
    We mainly need resultName = 'Endergebnis'.
    """
    if not match_results:
        return None, None

    for result in match_results:
        if result.get("resultName") == "Endergebnis":
            return result.get("pointsTeam1"), result.get("pointsTeam2")

    last_result = match_results[-1]
    return last_result.get("pointsTeam1"), last_result.get("pointsTeam2")


def create_postgres_engine():
    load_dotenv()

    host = os.getenv("POSTGRES_HOST")
    port = os.getenv("POSTGRES_PORT")
    database = os.getenv("POSTGRES_DB")
    user = os.getenv("POSTGRES_USER")
    password = os.getenv("POSTGRES_PASSWORD")

    if not all([host, port, database, user, password]):
        raise ValueError("Missing PostgreSQL environment variables. Please check your .env file.")

    password = quote_plus(password)

    database_url = f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{database}"

    return create_engine(database_url)


def load_bundesliga_matches():
    engine = create_postgres_engine()

    with open(RAW_FILE, "r", encoding="utf-8") as file:
        matches = json.load(file)

    rows = []

    for match in matches:
        group = match.get("group") or {}
        team1 = match.get("team1") or {}
        team2 = match.get("team2") or {}

        team1_goals, team2_goals = get_final_score(match.get("matchResults", []))

        row = {
            "match_id": match.get("matchID"),
            "match_datetime": match.get("matchDateTime"),
            "match_datetime_utc": match.get("matchDateTimeUTC"),

            "league_id": match.get("leagueId"),
            "league_name": match.get("leagueName"),
            "league_season": match.get("leagueSeason"),
            "league_shortcut": match.get("leagueShortcut"),

            "matchday_id": group.get("groupID"),
            "matchday_name": group.get("groupName"),
            "matchday_number": group.get("groupOrderID"),

            "team1_id": team1.get("teamId"),
            "team1_name": team1.get("teamName"),
            "team1_short_name": team1.get("shortName"),

            "team2_id": team2.get("teamId"),
            "team2_name": team2.get("teamName"),
            "team2_short_name": team2.get("shortName"),

            "team1_goals": team1_goals,
            "team2_goals": team2_goals,

            "match_is_finished": match.get("matchIsFinished"),
            "number_of_viewers": match.get("numberOfViewers"),
            "last_update_datetime": match.get("lastUpdateDateTime"),

            "raw_json": json.dumps(match, ensure_ascii=False),
        }

        rows.append(row)

    df = pd.DataFrame(rows)

    df.to_sql(
        name="bundesliga_matches",
        con=engine,
        schema="raw",
        if_exists="replace",
        index=False,
    )

    print("Data loaded successfully into PostgreSQL.")
    print("Table created/updated: raw.bundesliga_matches")
    print(f"Total rows loaded: {len(df)}")


if __name__ == "__main__":
    load_bundesliga_matches()