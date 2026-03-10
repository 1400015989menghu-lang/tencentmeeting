# Tencent Meeting Authentication Reference

## Authentication Method: TC3-HMAC-SHA256 (AK/SK)

### Required Environment Variables

| Variable | Description |
|----------|-------------|
| `TENCENT_MEETING_APP_ID` | Enterprise ID assigned by Tencent Meeting |
| `TENCENT_MEETING_SDK_ID` | Application ID (optional for early apps) |
| `TENCENT_MEETING_SECRET_ID` | SecretId, used as X-TC-Key header |
| `TENCENT_MEETING_SECRET_KEY` | SecretKey for HMAC-SHA256 signing |

### Required HTTP Headers

| Header | Description |
|--------|-------------|
| `Content-Type` | Must be `application/json` |
| `X-TC-Key` | SecretId |
| `X-TC-Timestamp` | UNIX timestamp (seconds). Requests >5 min from server time will fail |
| `X-TC-Nonce` | Random positive integer |
| `X-TC-Signature` | Computed HMAC-SHA256 signature (Base64 encoded) |
| `AppId` | Enterprise ID |
| `SdkId` | Application ID |
| `X-TC-Registered` | Must be `"1"` for account directory features |

### Signature Algorithm

String to sign:
```
HTTPMethod\nHeaderString\nURI\nRequestBody
```

Where HeaderString = `X-TC-Key={SecretId}&X-TC-Nonce={Nonce}&X-TC-Timestamp={Timestamp}`

Steps:
1. Build the string to sign
2. HMAC-SHA256 with SecretKey
3. Base64-encode the result

### API Base URL

```
https://api.meeting.qq.com
```

### Common Error Codes

| HTTP Status | Error Code | Description |
|-------------|-----------|-------------|
| 400 | 190004 | Invalid parameter |
| 400 | 500014 | Account has no permission |
| 403 | 9042 | No operation permission or auth failure |
| 500 | 9003 | Meeting does not exist |

### operator_id_type Values

| Value | Meaning |
|-------|---------|
| 1 | userid (enterprise user ID) |
| 2 | openid (OAuth user ID) |
| 3 | rooms_id (meeting room device ID) |

### instanceid Values (Common)

| Value | Device Type |
|-------|-------------|
| 0 | PC |
| 1 | Mac |
| 2 | Android |
| 3 | iOS |
| 4 | Web |
| 5 | iPad |
| 6 | Android Pad |
| 7 | MiniProgram |
