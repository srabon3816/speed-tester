# Private accounts and saved test history

The site uses Supabase Auth and PostgreSQL. Database row-level security (RLS)
limits regular accounts to their own profile and test history. An administrator
can see all profiles and test records. The website does not use a service-role
key; never put a Supabase secret key in this repository or in the browser.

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
4. In Authentication > URL Configuration, set the site URL to
   `https://srabon3816.github.io/speed-tester/` and add that same URL to the
   redirect allow list.
5. Register your account on the site and confirm the email.
6. In the SQL Editor, promote that account to administrator by replacing the
   email below with your registered email, then running the query:

   ```sql
   insert into public.speed_tester_admins (user_id)
   select id
   from auth.users
   where lower(email) = lower('owner@example.com')
   on conflict (user_id) do nothing;
   ```

   Sign out and back in (or refresh the page) to load the administrator view.

The SQL editor is the only supported way to grant the administrator role.
There is no public admin signup code, and browser users cannot edit the
administrator table.

## Data and free-plan limits

Registered users can read and clear their own saved test history. The site
administrator can read all registered names, email addresses, and test results.
Visitors who are not signed in can still run tests, but their results are not
saved to an account. Old browser-only history is not automatically imported,
because it cannot be reliably attributed to a particular account.

Supabase's Free plan is $0, but projects may pause after a week of inactivity,
have limited email delivery, and do not include downloadable database backups.
It is suitable for trying this setup, not a durability guarantee. Keep a
separate database export if the saved records matter.
