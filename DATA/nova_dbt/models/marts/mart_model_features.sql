-- Model girdileri: yalnızca davranış ve demografi.
-- Stres, ruh sağlığı ve GPA hedefle fazla iç içe olduğu için alınmadı.
select
    student_id,
    age,
    gender,
    academic_level,
    primary_platform,
    daily_usage_hours,
    weekend_extra_hours,
    device_type,
    sleep_duration_hours,
    sleep_quality_score,
    late_night_usage,
    social_comparison_frequency,
    overall_impact
from {{ ref('stg_social_media') }}
where overall_impact is not null
