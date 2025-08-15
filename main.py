import requests
import pandas as pd
import time
from typing import List, Dict, Any
from urllib.parse import quote
from bs4 import BeautifulSoup

SESSION = requests.Session()
BASE = "https://awakening.wiki/api.php"


def api(params: Dict[str, Any]) -> Dict[str, Any]:
    r = SESSION.get(BASE, params={**params, "format": "json"}, timeout=30)
    r.raise_for_status()
    return r.json()


def get_category_members(category: str, cmtype: str = "page") -> List[Dict[str, Any]]:
    members, cont = [], {}
    while True:
        params = {
            "action": "query",
            "list": "categorymembers",
            "cmtitle": f"Category:{category}",
            "cmlimit": "500",
            "cmtype": cmtype,
            **cont,
        }
        data = api(params)
        members += data["query"].get("categorymembers", [])
        cont = data.get("continue", {})
        if not cont:
            break
        time.sleep(0.2)
    return members


def get_page_wikitext(pageid: int) -> str:
    data = api({
        "action": "parse",
        "pageid": pageid,
        "prop": "wikitext",
    })
    return data["parse"]["wikitext"]["*"]


def get_page_parsed(pageid: int) -> Dict[str, Any]:
    data = api({
        "action": "parse",
        "pageid": pageid,
        "prop": "text|images",
    })
    html_text = data["parse"]["text"]["*"]
    images = data["parse"].get("images", [])
    return {"html": html_text, "images": images}


def extract_infobox_image_from_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    infobox = soup.select_one("table.infobox")
    if not infobox:
        return ""

    imgs = infobox.find_all("img")
    if not imgs:
        return ""

    def normalize(u: str) -> str:
        if not u:
            return ""
        return ("https:" + u) if u.startswith("//") else u

    return normalize(imgs[0].get("src", ""))


if __name__ == "__main__":
    ROOT_CATEGORY = "Schematics"  # or "Unique" depending on wiki taxonomy

    schem_pages = get_category_members(ROOT_CATEGORY)
    rows = []
    ingredient_rows = []

    for p in schem_pages:
        pageid = p["pageid"]
        title = p["title"]
        print(title)

        wikitext = get_page_wikitext(pageid)
        parsed = get_page_parsed(pageid)
        html = parsed["html"]
        image_url = extract_infobox_image_from_html(html)

        clean_title = title.replace("/Schematic", "").strip()

        rows.append({
            "Title": clean_title,
            "ImageURL": image_url,
            "PageURL": f"https://awakening.wiki/wiki/{quote(title.replace(' ', '_'))}",
            "Owned": "",
            "Notes": "",
        })

        time.sleep(0.2)

    df = pd.DataFrame(rows).sort_values("Title")

    df.to_csv("dune_unique_schematics.csv", index=False)

    print("Saved dune_unique_schematics.csv")
