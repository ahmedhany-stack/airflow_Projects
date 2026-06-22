from airflow.sdk import dag, task
from pendulum import datetime
from airflow.timetables.events import EventsTimetable

dates=EventsTimetable(
    event_dates=[ 
        datetime(year=2026, month=6, day=16, tz="Africa/Cairo"),
        datetime(year=2026, month=6, day=17, tz="Africa/Cairo"),
        datetime(year=2026, month=6, day=18, tz="Africa/Cairo"),
        datetime(year=2026, month=6, day=19, tz="Africa/Cairo")
    ]
)

@dag(
    dag_id="special_dag",
    catchup=True, 
    start_date=datetime(2026, 6, 12),
    end_date=datetime(2026, 6, 22),
    schedule=dates
)
def special_dag():
    @task.python
    def first_task(**kwargs):
        logical_date = kwargs['logical_date']
        
        print(f"logical_date: {logical_date}")
    task1 = first_task()

special_dag()
    
