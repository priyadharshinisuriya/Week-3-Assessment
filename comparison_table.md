
# Task 2 - Keyword vs Semantic Search Comparison

| Query | Keyword result | Semantic result |
|---|---|---|
| I cannot log in | No match | FAQ #6 - Account locked (0.51) |
| when is salary credited | FAQ #9 - Salary credited | FAQ #9 - Salary credited (0.67) |
| work from home rules | FAQ #8 - Equipment request | FAQ #1 - Remote work policy (0.46) |
| reset password | FAQ #5 - Password reset | FAQ #5 - Password reset (0.86) |

## Observations

1. Semantic search identified the account-lockout FAQ when keyword search returned no match.
2. Semantic search identified the remote-work policy instead of the equipment FAQ.
3. Both methods identified the correct salary FAQ.
4. Both methods identified the correct password-reset FAQ.

## Conclusion

Semantic search can understand the meaning of a query even when exact words do not match. Keyword search relies on matching words.
