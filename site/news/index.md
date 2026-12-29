---
layout: page
title: News
permalink: /news/
---

Lab-log posts, newest first.

{% for post in site.posts %}
- **[{{ post.title }}]({{ post.url }})** — {{ post.date | date: "%Y-%m-%d" }}
{% else %}
- Nothing yet.
{% endfor %}
