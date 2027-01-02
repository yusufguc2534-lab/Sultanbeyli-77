select
    social_comparison_frequency,
    gender,
    academic_level,
    count(*) as total_students,
    count(perceived_stress_score) as stress_students,
    round(avg(perceived_stress_score), 2) as avg_stress_score,
    round(avg(mental_health_index), 2) as avg_mental_health
from {{ ref('stg_social_media') }}
group by 1, 2, 3
