import boto3
import json
from datetime import datetime, timedelta
this_time_yesterday=(datetime.now() - timedelta(1)).strftime('%Y-%m-%dT%H:%M')
client = boto3.client('backup')
result=client.list_backup_jobs(ByCreatedAfter=this_time_yesterday)['BackupJobs']
type(result)
result2=result.pop()
type(result2)
result2.pop('BackupVaultName')
result2.pop('BackupVaultArn')
result2.pop('RecoveryPointArn')
result2.pop('CreatedBy')
result2.pop('IamRoleArn')
result2.pop('StartBy')
result3=json.dumps(result2, default=str)
type(result3)
print(result3)
