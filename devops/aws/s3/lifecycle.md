# S3 Lifecycle

## Apply the Lifecycle Policy
```bash
aws s3api put-bucket-lifecycle-configuration \
  --bucket dphe \
  --lifecycle-configuration file://lifecycle.json
```

## Verify the Configuration
```bash
aws s3api get-bucket-lifecycle-configuration --bucket dphe
```
