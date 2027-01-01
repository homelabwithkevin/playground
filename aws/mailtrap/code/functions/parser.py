import pandas as pd

from functions import utils

def parse_newsletter_csv_pandas(source_csv, bucket, newsletter_date):
    entries = []
    df = pd.read_csv(source_csv)
    df['cdn_photo'] = df['cdn_photo'].fillna('').astype(str) # Claude

    uploaded = False

    for index, row in df.iterrows():
        order = row['order']
        photo = row['file']
        cdn_photo = row['cdn_photo']
        title = row['title']
        description = row['description']

        if not cdn_photo.strip():
            extension = photo.split('.')[-1]
            cdn_file = f'{utils.randomword()}.{extension}'
            cdn_path = f'cdn/{newsletter_date}-newsletter/{cdn_file}'

            try:
                df.at[index, 'cdn_photo'] = cdn_path
                print(f'Uploading {photo} to S3 CDN: {cdn_path}')
                utils.upload_file(bucket, photo, cdn_path)
                uploaded = True
            except Exception as e:
                print(f'Failed to set cdn_photo: {e}')
                return

        entries.append({
            'order': order,
            'photo': photo,
            'cdn_photo': df.at[index, 'cdn_photo'],
            'title': title,
            'description': description
        })

    if uploaded:
        df.to_csv(source_csv, index=False)
        print(f'Saved {source_csv} with new CDN paths')
    else:
        print(f'Photos already uploaded to CDN')

    return entries

def parse_newsletter_csv(file):
    entries = []

    with open(file, "r") as f:
        lines = f.readlines()
        for line in lines:
            file, caption, description = line.split(",")
            if not file == "file":
                entries.append(
                    {"file": file, "caption": caption, "description": description}
                )

    return entries