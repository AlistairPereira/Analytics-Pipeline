select
    match_id,
    match_datetime,
    match_datetime_utc,

    league_id,
    league_name,
    league_season,
    league_shortcut,

    matchday_id,
    matchday_name,
    matchday_number,

    home_team_id,
    home_team_name,
    away_team_id,
    away_team_name,

    home_goals,
    away_goals,
    match_result,
    goal_difference,

    case
        when match_result = 'HOME_WIN' then 3
        when match_result = 'DRAW' then 1
        else 0
    end as home_points,

    case
        when match_result = 'AWAY_WIN' then 3
        when match_result = 'DRAW' then 1
        else 0
    end as away_points,

    match_is_finished,
    number_of_viewers,
    last_update_datetime

from {{ ref('stg_bundesliga_matches') }}