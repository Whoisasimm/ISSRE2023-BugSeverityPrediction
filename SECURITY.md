# Security Policy

## Supported Versions

We currently support the following versions with security updates:

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |
| < 1.0   | :x:                |

## Reporting a Vulnerability

We take security vulnerabilities seriously. If you discover a security issue, please follow these steps:

### 1. **Do Not** Open a Public Issue

Please do not disclose security vulnerabilities publicly until they have been addressed.

### 2. Report Privately

Send an email to: **ehsan.mashhadi1@ucalgary.ca**

Include the following information:
- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if you have one)

### 3. Response Timeline

- **Initial Response**: Within 48 hours
- **Status Update**: Within 7 days
- **Fix Timeline**: Depends on severity and complexity

### 4. Disclosure

Once the vulnerability is fixed:
- We will credit you (unless you prefer to remain anonymous)
- A security advisory will be published
- The fix will be released as soon as possible

## Security Best Practices

When using this software:

### Data Security
- **Never commit sensitive data** (API keys, credentials, private datasets) to the repository
- Use `.gitignore` to exclude sensitive files
- Sanitize datasets before sharing

### Dependency Security
- Regularly update dependencies: `pip install -U -r requirements.txt`
- Monitor for known vulnerabilities in dependencies
- Use virtual environments to isolate dependencies

### Model Security
- **Verify model checkpoints** before loading (check file hashes)
- Be cautious when loading models from untrusted sources
- Validate model inputs to prevent adversarial attacks

### API Keys and Credentials
If you're extending this project to use external APIs:
- Store credentials in environment variables
- Never hardcode API keys in source code
- Use `.env` files (and add `.env` to `.gitignore`)

### Example: Using Environment Variables

```python
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('API_KEY')
if not api_key:
    raise ValueError("API_KEY not found in environment variables")
```

## Known Issues

### Current Security Considerations

1. **Pickle Files**: The project uses pickle for model serialization. Only load pickle files from trusted sources as they can execute arbitrary code.

2. **Dependency Vulnerabilities**: Some dependencies may have known vulnerabilities. We recommend:
   ```bash
   pip install safety
   safety check
   ```

3. **Input Validation**: When processing user-provided code snippets, implement proper sanitization to prevent code injection.

## Security Updates

Security updates will be announced via:
- GitHub Security Advisories
- Release notes
- Email to registered users (if applicable)

## Attribution

We appreciate responsible disclosure and will acknowledge security researchers who help improve the project's security.

---

Last Updated: December 2025
