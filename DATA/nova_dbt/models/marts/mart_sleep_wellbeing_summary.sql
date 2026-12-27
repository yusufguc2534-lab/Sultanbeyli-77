with tiered as (
    select * from {{ ref('int_student_usage_tiers') }}
)
select
    age_group,
    primary_platform,
    usage_category,
    count(*) as total_students,
    round(avg(gpa), 2) as avg_gpa,
    round(avg(sleep_hours), 2) as avg_sleep_hours,
    round(avg(stress_score), 2) as avg_stress_score,
    round(avg(mental_health_score), 2) as avg_mental_health_score
from tiered
group by 1, 2, 3