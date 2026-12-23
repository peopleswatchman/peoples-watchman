# Sending the morning email

Done once a day by the daily edition task, after today's edition passed its checking team, was pushed, and is live on the site. It goes out through the MailerLite connector.

1. Run `python3 tools/morning.py morning-email.html`. It prints the edition's date, then the subject line. The file is in .gitignore; never commit it.
2. Stop if the date is not today's date in Central time. Never send yesterday's news.
3. Read the email. Every story must have today's wording, and the links must open pages that exist in this repo (`story/ID/`, `bill/ID/`). Don't rewrite the words here. If something is wrong, fix the edition first, then run step 1 again.
4. In MailerLite, use list_campaigns with status ready and then sent, both for today. If one is already named `Morning email YYYY-MM-DD` with today's date, stop. Never send twice in a day.
5. create_campaign:
   - name `Morning email YYYY-MM-DD`, type `regular`, subject as printed
   - from and reply_to `corrections@thepeopleswatchman.com`, from_name `The People’s Watchman`
   - groups `["207688701389571755"]` (the group "Morning email", and no other)
   - content: the whole file, unchanged. The `{$unsubscribe}` link must stay.
6. Check the answer: the only group is "Morning email", and `is_eligible_for_sending` is true. Then schedule_campaign with delivery `instant`.
7. Wait two minutes and use get_campaign. It should say `sent`.

If any step fails, or MailerLite asks for a payment, an upgrade or an account review: don't send, don't try another way, leave the news as it is, and tell the user what happened. Never upgrade or pay.

Never add, remove or resubscribe readers, and never put a reader's email address in this repo or in a message.

The free plan allows 250 readers and 2,500 emails a month. If the group has 70 or more active readers, say so in the closing message.
