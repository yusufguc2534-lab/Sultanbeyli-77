select
    late_night_usage,
    gender,
    academic_level,
    count(*) as total_students,
    round(avg(daily_usage_hours), 2) as avg_daily_hours,
    round(avg(sleep_duration_hours), 2) as avg_sleep_hours,
    round(avg(sleep_quality_score), 2) as avg_sleep_quality
from {{ ref('stg_social_media') }}
group by 1, 2, 3
