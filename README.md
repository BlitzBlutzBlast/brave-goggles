# Brave Search Goggles

Twelve [Brave Search Goggles](https://github.com/brave/goggles-quickstart), modeled on Kagi's built-in Lenses: Forums, Academic, Programming, PDFs, Fediverse, News 360, Usenet/Archive, Small Web, Recipes, Cyber Security and Jobs.

A goggle re-ranks Brave Search results with a list of URL rules. There are two modes:

- **Strict** goggles show *only* results matched by their rules (like a Kagi lens).
- **Ranking** goggles push matching results up (and spam down), but other results still appear when they're relevant.

## Goggles

| Goggle | Mode | What it does | Use it |
|---|---|---|---|
| [Forums](goggles/forums.goggle) | Ranking | Boosts forum threads and discussion sites from around the web (Reddit, Stack Exchange, Hacker News, Discourse, phpBB and others), in English and Spanish. | [Open in Brave](https://search.brave.com/goggles?goggles_id=https%3A%2F%2Fraw.githubusercontent.com%2FBlitzBlutzBlast%2Fbrave-goggles%2Fmain%2Fgoggles%2Fforums.goggle) |
| [Academic](goggles/academic.goggle) | Strict | Universities (.edu and international equivalents), journals, preprint servers and research databases, in English and Spanish. | [Open in Brave](https://search.brave.com/goggles?goggles_id=https%3A%2F%2Fraw.githubusercontent.com%2FBlitzBlutzBlast%2Fbrave-goggles%2Fmain%2Fgoggles%2Facademic.goggle) |
| [Programming](goggles/programming.goggle) | Ranking | Boosts official language and tool documentation and programming forums; pushes down copycat tutorial and content-farm sites. | [Open in Brave](https://search.brave.com/goggles?goggles_id=https%3A%2F%2Fraw.githubusercontent.com%2FBlitzBlutzBlast%2Fbrave-goggles%2Fmain%2Fgoggles%2Fprogramming.goggle) |
| [PDFs](goggles/pdfs.goggle) | Strict | Only PDF files. | [Open in Brave](https://search.brave.com/goggles?goggles_id=https%3A%2F%2Fraw.githubusercontent.com%2FBlitzBlutzBlast%2Fbrave-goggles%2Fmain%2Fgoggles%2Fpdfs.goggle) |
| [Fediverse Forums](goggles/fediverse_forums.goggle) | Strict | Lemmy, PieFed and Mbin discussions. | [Open in Brave](https://search.brave.com/goggles?goggles_id=https%3A%2F%2Fraw.githubusercontent.com%2FBlitzBlutzBlast%2Fbrave-goggles%2Fmain%2Fgoggles%2Ffediverse_forums.goggle) |
| [News 360](goggles/news_360.goggle) | Ranking | A broad, global view of the news in English and Spanish: wire services, international outlets, and center-left to center-right reporting. Removes hyper-partisan and conspiracy sites. | [Open in Brave](https://search.brave.com/goggles?goggles_id=https%3A%2F%2Fraw.githubusercontent.com%2FBlitzBlutzBlast%2Fbrave-goggles%2Fmain%2Fgoggles%2Fnews_360.goggle) |
| [Usenet/Archive](goggles/usenet_archive.goggle) | Strict | Usenet archives and Internet Archive collections (books, audio, video, software, texts), not the Wayback Machine. | [Open in Brave](https://search.brave.com/goggles?goggles_id=https%3A%2F%2Fraw.githubusercontent.com%2FBlitzBlutzBlast%2Fbrave-goggles%2Fmain%2Fgoggles%2Fusenet_archive.goggle) |
| [Small Web](goggles/small_web.goggle) | Ranking | Boosts independent, noncommercial personal blogs from Kagi's open Small Web list (~45k sites). | [Open in Brave](https://search.brave.com/goggles?goggles_id=https%3A%2F%2Fraw.githubusercontent.com%2FBlitzBlutzBlast%2Fbrave-goggles%2Fmain%2Fgoggles%2Fsmall_web.goggle) |
| [Recipes](goggles/recipes.goggle) | Ranking | Recipes from well-tested, high-quality cooking sites (English, plus a few Spanish-language ones); pushes down recipe spam and aggregators. | [Open in Brave](https://search.brave.com/goggles?goggles_id=https%3A%2F%2Fraw.githubusercontent.com%2FBlitzBlutzBlast%2Fbrave-goggles%2Fmain%2Fgoggles%2Frecipes.goggle) |
| [Fediverse Social](goggles/fediverse_social.goggle) | Strict | Mastodon and the social fediverse (Misskey, Pixelfed and others). | [Open in Brave](https://search.brave.com/goggles?goggles_id=https%3A%2F%2Fraw.githubusercontent.com%2FBlitzBlutzBlast%2Fbrave-goggles%2Fmain%2Fgoggles%2Ffediverse_social.goggle) |
| [Cyber Security](goggles/cyber_security.goggle) | Ranking | Boosts cyber security news, threat research, advisories and vulnerability databases (English, plus a few Spanish sources). | [Open in Brave](https://search.brave.com/goggles?goggles_id=https%3A%2F%2Fraw.githubusercontent.com%2FBlitzBlutzBlast%2Fbrave-goggles%2Fmain%2Fgoggles%2Fcyber_security.goggle) |
| [Jobs](goggles/jobs.goggle) | Ranking | Job listings straight from company career pages and applicant-tracking systems (Greenhouse, Lever, Ashby, Workday and others); pushes down job-spam aggregators. | [Open in Brave](https://search.brave.com/goggles?goggles_id=https%3A%2F%2Fraw.githubusercontent.com%2FBlitzBlutzBlast%2Fbrave-goggles%2Fmain%2Fgoggles%2Fjobs.goggle) |

## Setup (one time per goggle)

Brave only uses a goggle after it has been registered:

1. Go to <https://search.brave.com/goggles/create>.
2. Paste the goggle's raw URL, for example
   `https://raw.githubusercontent.com/BlitzBlutzBlast/brave-goggles/main/goggles/forums.goggle`
3. Submit. Brave fetches and validates it.

Then click **Open in Brave** in the table above and **follow** the goggle. Followed goggles show up in the Goggles menu on the results page.

**After editing a goggle**, submit the same URL on the create page again. Brave caches goggles and won't pick up changes otherwise.

All goggles are `public: false`: anyone with the link can use them, but they're not listed on Brave's Discover page. To list one, change its header to `! public: true` and resubmit.

## Limits compared to Kagi Lenses

- Only one goggle can be active at a time.
- Rules match URLs only: no keyword, region or date filters. For Jobs, use Brave's own **Past month** time filter.
- PDFs only catches files whose URL ends in `.pdf` (or a few known PDF paths). Brave's `filetype:pdf` operator also works.
- Fediverse goggles cover large and well-known servers, plus any server named `lemmy.*`, `mastodon.*` and so on. Small servers with other names are missed.

## Editing

Each `.goggle` file is plain text. One rule per line, `!` starts a comment:

```
$boost=3,site=example.com        boost a whole site (and its subdomains)
/forum/$boost=2                  boost any URL containing /forum/
/blog/$boost=2,site=example.com  boost a path on one site
$downrank=2,site=spam.com        push a site down
$discard,site=junk.com           remove a site entirely
$discard                         (alone) strict mode: drop everything not matched
```

Strength goes from 1 to 10. When rules conflict: `discard` > `boost` > `downrank`.

Check your changes before pushing:

```bash
python3 scripts/lint.py
```

### Small Web

`small_web.goggle` is generated from Kagi's open [Small Web list](https://github.com/kagisearch/smallweb) (MIT license). To refresh it:

```bash
curl -sSL -o smallweb.txt https://raw.githubusercontent.com/kagisearch/smallweb/main/smallweb.txt
python3 scripts/build_smallweb.py smallweb.txt > goggles/small_web.goggle
rm smallweb.txt
```

## License

MIT. The Small Web site list comes from kagisearch/smallweb (MIT).
