with source_data as (
    select * from {{ ref('stg_social_media') }}
),
cleaned as (
    select
        cast(student_id as varchar) as student_id,
        case
            when age is null then null
            when age < 18 then '18 Yaş Altı'
            when age <= 20 then '18-20 Yaş'
            else '21+ Yaş'
        end as age_group,
        gender,
        primary_platform,
        cast(daily_usage_hours as double) as daily_hours,
        cast(sleep_duration_hours as double) as sleep_hours,
        cast(academic_performance_gpa as double) as gpa,
        cast(perceived_stress_score as double) as stress_score,
        cast(mental_health_index as double) as mental_health_score
    from source_data
    where student_id is not null
)
select * from cleaned