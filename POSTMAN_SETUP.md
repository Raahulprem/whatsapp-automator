# 📮 Postman Setup for WhatsApp API

Complete guide to test your WhatsApp Automation API using Postman.

## 🚀 Quick Setup

### 1. Import Collection & Environment

**Option A: Import Files**

1. Open Postman
2. Click **Import** button
3. Import these files:
   - `WhatsApp_API.postman_collection.json` (API endpoints)
   - `WhatsApp_API.postman_environment.json` (variables)

**Option B: Import via URL**

```
Collection URL: file://path/to/WhatsApp_API.postman_collection.json
Environment URL: file://path/to/WhatsApp_API.postman_environment.json
```

### 2. Configure Environment Variables

1. Select **"WhatsApp API - Local"** environment
2. Update these variables:

| Variable | Current Value | Your Value |
|----------|---------------|------------|
| `base_url` | `http://localhost:8000` | ✅ Keep as-is |
| `api_key` | `demo-api-key-change-this` | ✅ Keep (from your server logs) |
| `test_phone_number` | `+917025650382` | ⚠️ **Change to your number** |

### 3. Start Your API Server

```bash
python start_api.py
```

Your server should show:

```
📚 API Documentation: http://localhost:8000/docs
🔑 API Key: demo-api-key-change-this
```

## 📋 Test Workflow

### Step 1: Health Checks ✅

Run these first to verify everything works:

1. **Health Check** - Basic server test (no auth needed)
2. **Root Info** - API information  
3. **API Status** - WhatsApp login status

### Step 2: Send Test Messages 📱

Try these message tests:

1. **Send Message Immediately** - Quick sync send
2. **Send Emoji Message** - Test emojis and formatting
3. **Send Long Message** - Test longer content

### Step 3: Queue Operations 📋

Test the async features:

1. **Send Message Async** - Queue a message
2. **Get Queue** - View queued messages  
3. **Get Message Status** - Check specific message
4. **Cancel Message** - Cancel queued message

### Step 4: Bulk Testing 📦

Test multiple messages:

1. Run all 3 **Bulk Send** requests quickly
2. Check **Get Queue** to see them queued
3. Watch them process automatically

## 🔧 Environment Variables Explained

### Pre-configured Variables

- **`{{base_url}}`** - API server URL (`http://localhost:8000`)
- **`{{api_key}}`** - Authentication token
- **`{{test_phone_number}}`** - Your phone number for testing
- **`{{message_id}}`** - Auto-saved from responses
- **`{{$timestamp}}`** - Postman dynamic timestamp

### Dynamic Variables

Postman automatically sets:

- Message IDs from responses
- Timestamps in messages
- Test results validation

## 📊 Expected Responses

### ✅ Successful Message Send

```json
{
  "success": true,
  "message_id": "abc123-def456-789",
  "status": "completed",
  "phone_number": "+917025650382",
  "message": "Hello from Postman! 🚀",
  "timestamp": "2024-08-16T13:30:00"
}
```

### ✅ Queue Status

```json
{
  "logged_in": true,
  "last_check": "2024-08-16T13:30:00",
  "queue_size": 2,
  "server_status": "running"
}
```

### ❌ Error Response

```json
{
  "success": false,
  "error": "WhatsApp not logged in",
  "message_id": "abc123-def456-789",
  "status": "failed"
}
```

## 🧪 Automated Tests

Each request includes automatic tests:

### ✅ Response Validation

- Status code is 200/201
- Response time < 30 seconds
- Required fields present

### 🔄 Auto-Population

- Message IDs saved for status checks
- Timestamps added to messages
- Variables updated between requests

## 🔍 Troubleshooting

### Common Issues

1. **"Unauthorized" (401)**
   - Check `api_key` variable
   - Verify server is running
   - Check Authorization header

2. **"Connection refused"**
   - Ensure server is running on port 8000
   - Check `base_url` variable
   - Verify no firewall blocking

3. **"WhatsApp not logged in"**
   - Check server logs
   - Visit `http://localhost:8000/docs`
   - Use "Reset Session" endpoint

4. **"Message failed"**
   - Verify phone number format (+country code)
   - Check if number has WhatsApp
   - Ensure target number is valid

### Debug Steps

1. **Check Server Status:**

   ```bash
   curl http://localhost:8000/health
   ```

2. **Verify API Key:**

   ```bash
   curl -H "Authorization: Bearer demo-api-key-change-this" \
        http://localhost:8000/status
   ```

3. **Test Simple Message:**

   ```bash
   curl -X POST "http://localhost:8000/send-immediate" \
     -H "Authorization: Bearer demo-api-key-change-this" \
     -H "Content-Type: application/json" \
     -d '{"phone_number": "+917025650382", "message": "Test"}'
   ```

## 📱 Testing Checklist

### Before Testing

- [ ] API server running (`python start_api.py`)
- [ ] WhatsApp Web logged in (check server logs)
- [ ] Postman collection imported
- [ ] Environment variables configured
- [ ] Test phone number updated

### Test Sequence

- [ ] Health Check ✅
- [ ] API Status ✅
- [ ] Send immediate message ✅
- [ ] Send async message ✅
- [ ] Check queue status ✅
- [ ] Get message status ✅
- [ ] Test bulk operations ✅

### Validation

- [ ] Messages received on phone ✅
- [ ] Status updates correctly ✅
- [ ] Queue processing works ✅
- [ ] Error handling works ✅

## 🎯 Advanced Usage

### Custom Headers

Add these for specific needs:

```
X-Request-ID: unique-request-id
X-Priority: high|normal|low
```

### Batch Testing

Use Postman Runner for:

- Multiple phone numbers
- Message templates
- Load testing
- Automated workflows

### Monitoring

Set up Postman Monitor for:

- API health checks
- Automated testing
- Performance monitoring
- Uptime verification

## 🔗 Useful Links

- **API Documentation**: `http://localhost:8000/docs`
- **Server Status**: `http://localhost:8000/status`
- **Health Check**: `http://localhost:8000/health`
- **Queue View**: `http://localhost:8000/queue`

---

**Happy Testing!** 📮🚀📱
