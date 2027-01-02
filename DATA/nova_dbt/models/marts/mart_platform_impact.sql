with intermediate as (
    select * from {{ ref('int_student_metrics') }}
)

select
    primary_platform,
    gender,
    academic_level,
    count(student_id) as total_students,
    round(avg(daily_usage_hours), 2) as avg_daily_hours,
    round(avg(academic_performance_gpa), 2) as avg_gpa,
    round(avg(perceived_stress_score), 2) as avg_stress_score,
    round(avg(mental_health_index), 2) as avg_mental_health
from intermediate
group by primary_platform, gender, academic_level