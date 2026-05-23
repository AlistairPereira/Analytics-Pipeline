with home_matches as (

    select
        home_team_id as team_id,
        home_team_name as team_name,
        league_season,
        1 as matches_played,

        case when match_result = 'HOME_WIN' then 1 else 0 end as wins,
        case when match_result = 'DRAW' then 1 else 0 end as draws,
        case when match_result = 'AWAY_WIN' then 1 else 0 end as losses,

        home_goals as goals_for,
        away_goals as goals_against,
        home_points as points

    from {{ ref('fact_matches') }}
    where match_is_finished = true

),

away_matches as (

    select
        away_team_id as team_id,
        away_team_name as team_name,
        league_season,
        1 as matches_played,

        case when match_result = 'AWAY_WIN' then 1 else 0 end as wins,
        case when match_result = 'DRAW' then 1 else 0 end as draws,
        case when match_result = 'HOME_WIN' then 1 else 0 end as losses,

        away_goals as goals_for,
        home_goals as goals_against,
        away_points as points

    from {{ ref('fact_matches') }}
    where match_is_finished = true

),

combined_matches as (

    select * from home_matches
    union all
    select * from away_matches

)

select
    team_id,
    team_name,
    league_season,

    sum(matches_played) as matches_played,
    sum(wins) as wins,
    sum(draws) as draws,
    sum(losses) as losses,

    sum(goals_for) as goals_for,
    sum(goals_against) as goals_against,
    sum(goals_for) - sum(goals_against) as goal_difference,

    sum(points) as points

from combined_matches

group by
    team_id,
    team_name,
    league_season

order by
    points desc,
    goal_difference desc,
    goals_for desc