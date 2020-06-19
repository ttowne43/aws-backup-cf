import boto3
ec2_client = boto3.client('ec2')
regions = [region['RegionName']
  for region in ec2_client.describe_regions()['Regions']]
for region in regions:
  print("Region:", region)

