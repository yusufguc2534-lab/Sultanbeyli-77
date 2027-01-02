with base as (
    select * from {{ ref('stg_student_lifestyle') }}
)
select
    *,
    case
        when daily_hours is null then null
        when daily_hours < 3 then 'Düşük Kullanıcı (<3s)'
        when daily_hours <= 6 then 'Orta Kullanıcı (3-6s)'
        else 'Yüksek Kullanıcı (>6s)'
    end as usage_category
from base