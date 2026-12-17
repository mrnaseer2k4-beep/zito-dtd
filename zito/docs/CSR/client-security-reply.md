# Client reply — security review (paste-ready)

Thank you for sharing these findings and for the clear ask to move forward on a full security review of the Commercial Business web application.

We understand the core risks as follows: credentials and other sensitive values are embedded in the client and can be exposed to anyone who inspects the shipped application; a single shared credential model makes clean revocation difficult without affecting all customers; non-production systems appear to be reachable from production builds; and session expiration is not behaving as intended, which weakens logout and account protection.

Our recommended path is staged and practical:

1. **Contain** — rotate exposed credentials and stop shipping unsafe configuration in production releases  
2. **Assess** — complete a full review of the application against the areas you listed  
3. **Remediate** — address critical authentication and configuration issues end to end  
4. **Harden** — broader security and dependency improvements  
5. **Verify & release** — regression checks and a controlled production rollout  

CodesOrbit can deliver the client and API changes as one coordinated effort. We have not completed a full audit yet; that assessment is part of the plan above.

**Next step:** Please confirm approval to kick off containment and assessment, and share preferred timing for credential rotation and production cutover so we can schedule against your release windows.
