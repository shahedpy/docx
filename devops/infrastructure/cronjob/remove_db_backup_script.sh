#!/bin/bash

bucket_name="dphe"
directory_path="pmis/databases"

current_date=$(date -u +%Y-%m-%d)

one_month_ago=$(date -u -d "1 month ago" +%Y-%m-%d)

objects=$(aws s3api list-objects --bucket "$bucket_name" --prefix "$directory_path" --output json --query "Contents[?LastModified<='$one_month_ago'].Key")

for object in $objects; do
    aws s3 rm "s3://$bucket_name/$object"
    echo "Deleted: $object"
done

echo "Old files older than one month in $directory_path have been removed."
