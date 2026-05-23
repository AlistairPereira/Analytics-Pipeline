select
    match_id,
    cast(match_datetime as timestamp) as match_datetime,
    cast(match_datetime_utc as timestamp) as match_datetime_utc,

    league_id,
    league_name,
    league_season,
    league_shortcut,

    matchday_id,
    matchday_name,
    matchday_number,

    team1_id as home_team_id,
    team1_name as home_team_name,
    team1_short_name as home_team_short_name,

    team2_id as away_team_id,
    team2_name as away_team_name,
    team2_short_name as away_team_short_name,

    team1_goals as home_goals,
    team2_goals as away_goals,

    case
        when team1_goals > team2_goals then 'HOME_WIN'
        when team1_goals < team2_goals then 'AWAY_WIN'
        when team1_goals = team2_goals then 'DRAW'
        else 'NOT_PLAYED'
    end as match_result,

    team1_goals - team2_goals as goal_difference,

    match_is_finished,
    number_of_viewers,
    cast(last_update_datetime as timestamp) as last_update_datetime,

    raw_json

from {{ source('raw', 'bundesliga_matches') }}