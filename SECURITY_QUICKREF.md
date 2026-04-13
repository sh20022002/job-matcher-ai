# 🔐 SECURITY QUICK REFERENCE CARD

**Print this page and keep at desk during fixes**

---

## THE 6 CRITICAL ISSUES (WEEK 1 PRIORITY)

```
┌─────────────────────────────────────────────────────────────┐
│ CRITICAL ISSUE #1: NO AUTHENTICATION                        │
├─────────────────────────────────────────────────────────────┤
│ Status: 🔴 UNFIXED                                          │
│ Current: curl http://localhost:8000/api/jobs → ALL DATA     │
│ Fix: Add JWT token requirement to all endpoints             │
│ Time: 4-6 hours                                             │
│ File: backend/security.py (CREATE NEW)                      │
│ Also: backend/main.py (UPDATE)                              │
│ Impact: Anyone can access any data                          │
│ See: SECURITY_FIXES.md Section 1                            │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ CRITICAL ISSUE #2: PLAINTEXT PII IN DATABASE                │
├─────────────────────────────────────────────────────────────┤
│ Status: 🔴 UNFIXED                                          │
│ Exposed: Emails, phones, names, resumes                     │
│ Current: Stored as plain text in MongoDB                    │
│ Fix: Encrypt with cryptography.Fernet                       │
│ Time: 6-8 hours                                             │
│ File: backend/encryption.py (CREATE NEW)                    │
│ Also: backend/models.py, database.py (UPDATE)               │
│ Impact: Breach = identity theft                             │
│ Legal: GDPR fine €20M                                       │
│ See: SECURITY_FIXES.md Section 2                            │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ CRITICAL ISSUE #3: FILE UPLOAD NOT VALIDATED                │
├─────────────────────────────────────────────────────────────┤
│ Status: 🔴 UNFIXED                                          │
│ Problems: No type check, no size limit, path traversal      │
│ Current: Accepts .exe, .sh, 1GB+ files                      │
│ Fix: Create validator with type/size/signature checks       │
│ Time: 2-3 hours                                             │
│ File: backend/validators.py (CREATE NEW)                    │
│ Also: backend/main.py upload endpoint (UPDATE)              │
│ Impact: Malware upload, RCE, disk full                      │
│ See: SECURITY_FIXES.md Section 3                            │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ CRITICAL ISSUE #4: MONGODB HAS NO PASSWORD                  │
├─────────────────────────────────────────────────────────────┤
│ Status: 🔴 UNFIXED                                          │
│ Current: mongodb://localhost:27017 (no auth)                │
│ Problems: Any network access = full database access         │
│ Fix: Start MongoDB with auth, set password                  │
│ Time: 30 minutes                                            │
│ Files: docker-compose.yml (UPDATE)                          │
│ Also: .env, config.py (UPDATE)                              │
│ Impact: Complete database compromise                        │
│ See: SECURITY_FIXES.md Section 5                            │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ CRITICAL ISSUE #5: NO OWNERSHIP VERIFICATION                │
├─────────────────────────────────────────────────────────────┤
│ Status: 🔴 UNFIXED                                          │
│ Current: GET /api/jobs/{ANY_ID} returns data                │
│ Attack: /jobs/1, /jobs/2, /jobs/3... all work!              │
│ Fix: Check user_id on all data access                       │
│ Time: 3-4 hours                                             │
│ File: backend/models.py, database.py (UPDATE)               │
│ Also: backend/main.py (UPDATE all endpoints)                │
│ Impact: Complete data enumeration/theft                     │
│ See: SECURITY_FIXES.md Section 1 & 5                        │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ CRITICAL ISSUE #6: PERMISSIVE CORS                          │
├─────────────────────────────────────────────────────────────┤
│ Status: 🔴 UNFIXED                                          │
│ Current: allow_methods=["*"], allow_headers=["*"]           │
│ Problems: CSRF attacks, unrestricted access                 │
│ Fix: Update CORS config with specific values                │
│ Time: 30 minutes                                            │
│ File: backend/main.py (UPDATE)                              │
│ Impact: Browser-based attacks                               │
│ See: SECURITY_FIXES.md Section 4                            │
└─────────────────────────────────────────────────────────────┘
```

---

## QUICK FIX ORDER (WEEK 1)

```
Day 1:
   ↓
   1. JWT Authentication (4-6 hrs)
   │  └─ Blocks all unauthenticated access
   │
   2. CORS Fix (30 min)
      └─ Blocks cross-origin attacks

Day 2:
   ↓
   3. File Upload Validation (2-3 hrs)
   │  └─ Prevents malicious files
   │
   4. Database Authentication (30 min)
      └─ Adds password to MongoDB

Day 3:
   ↓
   5. PII Encryption (6-8 hrs)
      └─ Encrypt email/phone/resume

Day 4:
   ↓
   6. Ownership Verification (3-4 hrs)
      └─ Add user_id checks

Day 5:
   ↓
   7. Rate Limiting (1-2 hrs)
      └─ Prevent brute force

   8. Security Headers (30 min)
      └─ Add X-* headers

   9. Testing & Validation (2-3 hrs)
      └─ Verify all fixes work
```

---

## QUICK REFERENCE: WHICH FILE TO EDIT

```
AUTHENTICATION ISSUES?
   → backend/main.py (add decorators)
   → backend/security.py (create new)
   → backend/config.py (add settings)

ENCRYPTION ISSUES?
   → backend/encryption.py (create new)
   → backend/models.py (add validators)
   → backend/services/database.py (use encryption)

FILE UPLOAD ISSUES?
   → backend/main.py (update endpoint)
   → backend/validators.py (create new)

DATABASE ISSUES?
   → docker-compose.yml (add auth)
   → .env (add password)
   → backend/config.py (update connection)

API SECURITY ISSUES?
   → backend/main.py (CORS, headers, rate limit)

ERROR HANDLING?
   → backend/errors.py (create new)
   → All service files (update exception handling)

HARDCODED URLs?
   → frontend/.env (create file)
   → frontend/src/components/ (use process.env)
```

---

## BEFORE YOU START

### Prerequisites
```bash
pip install python-jose[cryptography]  # JWT
pip install cryptography               # Encryption
pip install slowapi                    # Rate limiting
pip install passlib                    # Password hashing
```

### Check Your Dependencies
```bash
pip list | grep -E "jose|cryptography|slowapi|passlib"
```

### Environment Changes Needed
```
ADD to .env:
  SECRET_KEY=your-random-secret-key-here
  MONGODB_PASSWORD=strong-password
  JWT_ALGORITHM=HS256
  ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

## TESTING AS YOU FIX

```bash
# After JWT fix:
pytest tests/test_security.py::TestAuthenticationSecurity -v

# After encryption fix:
pytest tests/test_security.py::TestDataEncryptionSecurity -v

# After file upload fix:
pytest tests/test_security.py::TestFileUploadSecurity -v

# After database fix:
pytest tests/test_security.py::TestDatabaseSecurityVulnerabilities -v

# All security tests:
pytest tests/test_security.py -v
```

---

## FILES YOU'LL CREATE

```
backend/
  ├─ security.py          (NEW - JWT, auth functions)
  ├─ encryption.py        (NEW - Encrypt/decrypt PII)
  ├─ validators.py        (NEW - File, input validation)
  ├─ logging_config.py    (NEW - Logging setup)
  └─ errors.py            (NEW - Custom exceptions)

frontend/
  └─ .env                 (NEW - Environment variables)
```

---

## FILES YOU'LL MODIFY

```
WEEK 1 (Critical):
  backend/main.py           (Update CORS, add auth, validate files)
  backend/config.py         (Add JWT, encryption settings)
  backend/models.py         (Add user_id, encryption fields)
  backend/services/database.py (Add auth, user checks)
  docker-compose.yml        (Add MongoDB auth)
  .env                      (Add secrets)

WEEK 2 (High):
  backend/services/         (Fix error handling, logging)
  frontend/src/components/  (Remove hardcoded URLs)

WEEK 3 (Medium):
  backend/services/whatsapp_scraper.py (Add consent)
```

---

## COMPLIANCE CHECKLIST

```
BEFORE PRODUCTION USE:
☐ JWT authentication on ALL endpoints
☐ PII encrypted at rest (email, phone)
☐ Database requires password
☐ File upload validated (type, size)
☐ User ownership verified (can't access others' data)
☐ Rate limiting enabled (prevent brute force)
☐ Error messages are generic (no paths/keys)
☐ Security headers added (X-*)
☐ CORS restricted (not allow all)
☐ Logging functional (audit trail)
☐ Security test suite passes (pytest)
☐ No hardcoded secrets in code
☐ .env file not in git
☐ GDPR/CCPA compliance review done
☐ Penetration testing passed

If any are ☐ → DO NOT DEPLOY
```

---

## QUICK DEBUGGING

```
"JWT not working?"
  → Check SECRET_KEY in .env
  → Check JWT_ALGORITHM matches
  → Run: python -c "from jose import jwt; print('OK')"

"Encryption errors?"
  → Check cryptography installed: pip list | grep crypt
  → Check key format (must be bytes)
  → Run: python -c "from cryptography.fernet import Fernet; print('OK')"

"File upload fails?"
  → Check file extension is .pdf
  → Check file size < 10MB
  → Check data/ directory exists and writable

"MongoDB auth fails?"
  → Check password in MONGODB_URL
  → Check format: mongodb://user:pass@host:port
  → Run: mongo -u admin -p password localhost:27017/admin

"Tests failing?"
  → Run: pytest tests/test_security.py -v
  → Check each failure message
  → See SECURITY_FIXES.md for solution
```

---

## TIMELINE ESTIMATE

```
Day 1:  4-6 hrs (JWT auth)
Day 2:  2-4 hrs (CORS, docs)
Day 3:  8-10 hrs (File upload, database)
Day 4:  6-8 hrs (Encryption, ownership)
Day 5:  3-4 hrs (Rate limiting, testing)
Week 2: 32 hrs (Error handling, logging, etc)
Week 3: 16 hrs (Medium priority fixes)

TOTAL: 3-4 weeks to prod-ready
```

---

## SUCCESS INDICATORS

You're done when:

✅ All WEEK 1 fixes implemented
✅ `pytest tests/test_security.py` passes
✅ No hardcoded secrets in code
✅ CORS restricted to specific origins
✅ Rate limiting working
✅ Encryption/Decryption working
✅ Database requires password
✅ All endpoints require JWT token
✅ Error messages are user-friendly
✅ Logging shows audit trail

---

## KEEP THIS HANDY

```
Emergency Fixes (if compromise happens):
  1. Kill production instance
  2. Review database access logs
  3. Check git history for secrets
  4. Notify all users (if personal data exposed)
  5. Run security audit
  6. Implement ALL fixes
  7. Penetration test
  8. Redeploy to production
  9. Monitor closely

Do NOT deploy incrementally with user data.
```

---

**Last Updated:** April 13, 2026  
**Keep this card visible while working**  
**Reference SECURITY_FIXES.md for actual code**
