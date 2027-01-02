select
    academic_level,
    device_type,
    count(*) as total_students,
    round(avg(daily_usage_hours), 2) as avg_daily_hours,
    round(avg(daily_usage_hours + weekend_extra_hours), 2) as avg_weekend_hours,
    round(avg(mental_health_index), 2) as avg_mental_health
from {{ ref('stg_social_media') }}
group by 1, 2
order by 1, 2
