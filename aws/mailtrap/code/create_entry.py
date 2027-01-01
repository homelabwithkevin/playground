import boto3
import os
import shutil

from functions import utils, parser, newsletter

client = boto3.client("s3")

bucket_name = "hlb-mailtrap-s3-prod"
cloudfront = "https://d5m8h4cywoih5.cloudfront.net"
base_url = "https://ginger.homelabwithkevin.com"
htmx_version = "2.0.2"
newsletter_date = '2027-01-02'
word_date = 'January 2nd, 2027'
source_csv = f'{newsletter_date}.csv'
# newsletter_date = utils.today_newsletter()

last_newsletter_date = "2026-12-26"
last_newsletter_best = f"{cloudfront}/cdn/2026-12-26-newsletter/ochrtrytwu.jpg"

opening_entry = f"""
<p>Happy New Year everyone. Ginger and I partied hard...</p>

<p>...between movies, TV, and gaming...</p>

<p>...tired us out!</p>

<p>Here's last week's voting results: <a href="{base_url}/vote?newsletter={last_newsletter_date}&utm_source=newsletter" target="_blank">here</a>.</p>

<p>And here's my favorite photo from last week.</p>

<div class="grid grid-cols-2 gap-3 mb-4">
    <img src="{last_newsletter_best}">
</div>
"""

# Backup the source CSV before parsing
if os.path.exists(source_csv):
    print(f'Backing up original CSV...')
    shutil.copy(source_csv, f"{source_csv}.org")

# Parse CSV and upload to CDN
entries = parser.parse_newsletter_csv_pandas(source_csv, bucket_name, newsletter_date)

# Create
newsletter_html_content = newsletter.create(entries, word_date, opening_entry, base_url, htmx_version, newsletter_date, cloudfront)
maizzle_newsletter_html_content = newsletter.create_maizzle(entries, word_date, opening_entry, base_url, newsletter_date, cloudfront)

# Upload
complete_newsletter = "newsletter.html"
cdn_complete_newsletter = f"cdn/{newsletter_date}-newsletter/newsletter.html"

# utils.upload_file(bucket_name, complete_newsletter, cdn_complete_newsletter, "text/html")

# Have to convert tailwind to inline styles
# Email
# send_email(newsletter_html_content, word_date, "kevin@homelabwithkevin.com")