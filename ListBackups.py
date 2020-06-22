import boto3
from datetime import datetime, timedelta
this_time_yesterday=(datetime.now() - timedelta(1)).strftime('%Y-%m-%dT%H:%M')
client = boto3.client('backup')
result=client.list_backup_jobs(ByCreatedAfter=this_time_yesterday)['BackupJobs']
print(result)

