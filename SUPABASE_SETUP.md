# Private test history and owner dashboard

Visitors do not sign in. Supabase creates a private anonymous identity for each
browser, and PostgreSQL row-level security (RLS) limits it to that browser's
test history. Only the separately authenticated site owner can view all cloud
results. The site does not collect visitor names or email addresses and does
not use a service-role key.

## Free setup

1. Create a Supabase project on its Free plan.
2. In the Supabase SQL Editor, run `supabase/schema.sql`.
3. In Project Settings > API, copy the Project URL and the public
   publishable/anon key into `supabase-config.js`:

   ```js
   window.SPEED_TEST_CONFIG = {
     supabaseUrl: "https://your-project.supabase.co",
     supabaseAnonKey: "your-public-publishable-or-anon-key",
   };
   ```

   The publishable/anon key is intended for browser use. Do not use a
   `service_role` or secret key.
4. In Authentication settings, enable anonymous sign-ins.
5. In Authentication > URL Configuration, set the site URL to
   `https://srabon3816.github.io/speed-tester/` and add both the site URL and
   `https://srabon3816.github.io/speed-tester/admin.html` to the redirect allow
   list.
6. Open `https://srabon3816.github.io/speed-tester/admin.html`, create the
   owner account, and confirm its email.
7. In the SQL Editor, promote that owner account by replacing the email below
   with the registered email, then running the query:

   ```sql
   insert into public.speed_tester_admins (user_id)
   select id
   from auth.users
   where lower(email) = lower('owner@example.com')
   on conflict (user_id) do nothing;
   ```

   Sign in again on `admin.html` to see the owner dashboard.

The SQL editor is the only way to grant the administrator role. Public test
visitors cannot edit the administrator table or see other browser histories.

## Data and free-plan limits

When cloud storage is configured, each browser can read and clear only its own
test history. The owner dashboard can read all cloud results and their
anonymous browser IDs. Clearing browser site data makes that browser's cloud
history inaccessible to the visitor, although the owner can still see the
stored records. Existing browser-only history is not automatically uploaded.

Supabase's Free plan is $0, but projects may pause after a week of inactivity,
have limited email delivery, and do not include downloadable database backups.
It is suitable for trying this setup, not a durability guarantee. Keep a
separate database export if the saved records matter.
