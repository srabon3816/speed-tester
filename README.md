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

## History and owner dashboard

Visitors do not need an account or login. Without cloud configuration, history
stays in that browser. With Supabase configured, each browser gets a private
anonymous identity; database row-level security keeps its history separate from
other browsers. The owner can view all cloud results at `admin.html`, which has
its own protected owner sign-in. Visitor names and emails are not collected.

Follow [SUPABASE_SETUP.md](./SUPABASE_SETUP.md) to enable the free cloud
database, or leave `supabase-config.js` empty to keep history browser-only.
Never put a Supabase service-role or secret key in the website or repository.
