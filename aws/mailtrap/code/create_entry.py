import boto3
import os
import shutil

from functions import utils, parser

client = boto3.client("s3")

bucket_name = "hlb-mailtrap-s3-prod"
cloudfront = "https://d5m8h4cywoih5.cloudfront.net"
base_url = "https://ginger.homelabwithkevin.com"
htmx_version = "2.0.2"
newsletter_date = utils.today_newsletter()
newsletter = f"cdn/{newsletter_date}-newsletter"

opening_entry = f"""
<p>
    This week it's been warming up in my area. Ginger has been enjoying the porch (from inside).
</p>
</br>

<p>
    She has also started figuring out that I store pasta and other dry goods in a cupboard. She figured out how to open the cupboard. I heard her meowing one day and turns out she got stuck! I'll have to get a child-proof lock for her the next time I'm at the store. What a smart kitty!
</p>
</br>

<p>
    Here's last week's voting results: <a href="{base_url}/vote?newsletter=2025-03-08&utm_source=newsletter" target="_blank">here</a>.
</p>
</br>

<p>
    And here's my favorite photo from last week.
    <div class="grid grid-cols grid-cols-2 space-x-3 mb-4">
        <img src="https://d5m8h4cywoih5.cloudfront.net/cdn/2025-03-08-newsletter/nvkcrdahzw.jpg">
    </div>
</p>
"""

# Backup the source CSV before parsing
if os.path.exists(source_csv):
    print(f'Backing up original CSV.')
    shutil.copy(source_csv, f"{source_csv}.org")

# Parse CSV and upload to CDN
entries = parser.parse_newsletter_csv_pandas(source_csv, bucket_name, newsletter_date)

# Create
newsletter_html_content = create_newsletter(entries, word_date, opening_entry)
maizzle_newsletter_html_content = create_newsletter_maizzle(entries, word_date, opening_entry)

# Upload
complete_newsletter = "newsletter.html"
cdn_complete_newsletter = f"{newsletter}/newsletter.html"
# utils.upload_file(bucket_name, complete_newsletter, cdn_complete_newsletter, "text/html")

# Have to convert tailwind to inline styles
# Email
# send_email(newsletter_html_content, word_date, "kevin@homelabwithkevin.com")