# Speed Tester

A responsive internet speed test that measures ping, jitter, download speed,
and upload speed. Internet tests use Cloudflare's public speed test servers.

## Live site

[Open Speed Tester](https://srabon3816.github.io/speed-tester/)

## Local Wi-Fi test

1. Install Python 3 on the computer running the test.
2. Double-click `start.bat`.
3. Use the local address on that computer, or open the network address from
   another device on the same Wi-Fi.

Local mode measures the connection between the device and the computer running
the server.

## Accounts and saved history

The site can use Supabase Auth and PostgreSQL to save test results to signed-in
accounts. Row-level security lets each user access only their own profile and
history; the site administrator can view all profiles and results. Signed-out
tests are not saved.

Set up the free Supabase project by following
[SUPABASE_SETUP.md](./SUPABASE_SETUP.md). Until a project URL and public
publishable/anon key are added to `supabase-config.js`, account features remain
unavailable, but speed tests still work. Never put a Supabase service-role or
secret key in the website or repository.
