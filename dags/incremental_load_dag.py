from airflow.sdk import dag, task
from pendulum import datetime
from airflow.timetables.interval import CronDataIntervalTimetable

@dag(
    dag_id="incremental_load_dag",
    catchup=True, 
    start_date=datetime(2026, 6, 16),
    end_date=datetime(2026, 6, 20),
    schedule=CronDataIntervalTimetable("@daily", timezone="Africa/Cairo")
)
def incremental_load_dag():
    
    @task.python
    def incremental_data_fetch(**kwargs):
        date_interval_start = kwargs['data_interval_start']
        date_interval_end = kwargs['data_interval_end']
        print(f"Fetching data for the interval: {date_interval_start} to {date_interval_end}")
    
    # التعديل هنا: استخدمنا الـ Jinja templating جوة الـ string مباشرة
    @task.bash
    def process_data():
        return "echo 'Processing data from {{ data_interval_start }} to {{ data_interval_end }}'"
    
    fetch_task = incremental_data_fetch()
    process_task = process_data()
    
    fetch_task >> process_task

incremental_load_dag()