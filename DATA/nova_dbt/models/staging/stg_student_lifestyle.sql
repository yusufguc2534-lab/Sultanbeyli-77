with source_data as (
    select * from {{ ref('stg_social_media') }}
),
cleaned as (
    select
        cast(student_id as varchar) as student_id,
        case
            when age is null then null
            when age < 18 then '18 alti'
            when age <= 21 then '18-21'
            when age <= 25 then '22-25'
            else '26 ve ustu'
        end as age_group,
        gender,
        primary_platform,
        cast(daily_usage_hours as double) as daily_hours,
        cast(sleep_duration_hours as double) as sleep_hours,
        cast(null as double) as gpa, -- gecici: gercek sutun adini yaz
        cast(perceived_stress_score as double) as stress_score,
        cast(mental_health_index as double) as mental_health_score
    from source_data
    where student_id is not null
)
select * from cleaned