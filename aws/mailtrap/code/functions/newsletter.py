def create(entries, date, first_entry, base_url, htmx_version, newsletter_date, cloudfront):
    posts = ""
    header = f"""
    <html>
        <head>
            <script src="https://cdn.tailwindcss.com"></script>
            <script src="https://unpkg.com/htmx.org@{htmx_version}"></script>
            <title>Ginger Pictures - Week of {date}</title>
        </head>
        <div class="flex justify-center mt-8 max-w-[400px] lg:max-w-full">
        <div class="grid grid-flow-rows max-w-[380px] lg:max-w-[1000px]">
    """

    intro = f"""
    <div class="mb-4 mt-4">
        <div class="text-center content-center justify-center m-4">
            <div class="text-3xl font-bold mb-8">Ginger Pictures - Week of {date}</div>
            <a href="{base_url}/newsletter/{newsletter_date}" target="_blank">View in Browser</a>
             |
            <a href="{base_url}/archive?utm_source=newsletter" target="_blank">Archive</a>
        </div>
        <div class="font-bold">Intro</div>
        <div>
            {first_entry}
        </div>
        <div class="hidden">
            <img src="{base_url}/?utm_source=newsletter"/>
        </div>
    </div>
    """

    x = 0
    for entry in entries:

        if x == 0:
            x += 1
            pass

        extension = entry["photo"].split(".")[-1]
        if extension == "mp4":
            posts += f"""
            <div class="mb-6">
                <div>
                    <div class="font-bold">{entry['title']} </div>
                    <div>{entry['description']}</div>
                    <video controls src="{cloudfront}/{entry['cdn_photo']}" class="max-h-[600px]">
                </div>
            </div>
            """
        else:
            posts += f"""
            <div class="mb-6">
                <div>
                    <div class="font-bold">{entry['title']} </div>
                    <div>{entry['description']}</div>
                    <a href="{base_url}/vote?newsletter={newsletter_date}&file={entry['cdn_photo']}&user=newsletter" target='_blank'>Vote!</a>
                    <img src="{cloudfront}/{entry['cdn_photo']}" class="max-h-[600px]">
                </div>
            </div>
            """
    end = f"""
        </div>
    </html>
    """

    content_newsletter = header + intro + posts + end
    with open("newsletter.html", "w") as f:
        f.write(content_newsletter)

    print(f"Created newsletter!")
    return content_newsletter

def create_maizzle(entries, date, first_entry, base_url, newsletter_date, cloudfront):
    posts = ""
    header = f"""
<x-main>
    <div class="flex justify-center mt-8">
    <div class="grid grid-flow-rows max-w-[1000px]">
"""

    intro = f"""
<div class="mb-4 mt-4">
    <div class="text-center content-center justify-center m-4">
        <div class="text-3xl font-bold mb-8">Ginger Pictures - Week of {date}</div>
        <a href="{base_url}/newsletter/{newsletter_date}" target="_blank">View in Browser</a>
            |
        <a href="{base_url}/archive?utm_source=newsletter" target="_blank">Archive</a>
    </div>
    <div class="font-bold">Intro</div>
    <div>
        {first_entry}
    </div>
</div>
"""

    x = 0
    for entry in entries:

        if x == 0:
            x += 1
            pass

        posts += f"""
        <div class="mb-6">
            <div>
                <div class="font-bold">{entry['title']}</div>
                <div>{entry['description']}</div>
                <div>
                    <a href="{base_url}/vote?newsletter={newsletter_date}&file={entry['cdn_photo']}&user=newsletter" target='_blank'>Vote!</a>
                </div>
                <div>
                    <img src="{cloudfront}/{entry['cdn_photo']}" class="max-h-[600px]">
                </div>
            </div>
        </div>
        """
    end = f"""
        <div>
            <img src="{base_url}/?utm_source=mailtrap-maizzle&newsletter={newsletter_date}&user={{{{template}}}}">
        </div>
    </x-main>
    """

    content_newsletter = header + intro + posts + end
    with open("newsletter_maizzle.html", "w") as f:
        f.write(content_newsletter)

    print(f"Created newsletter for maizzle!")
    return content_newsletter