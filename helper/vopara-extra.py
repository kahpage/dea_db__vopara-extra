# Notes:
import json
import sys
from pathlib import Path
from typing import Any

# Add project root to sys.path (find the directory containing db_structs.py)
_root = Path(__file__).resolve().parent
while _root.parent != _root:
    if (_root / "db_structs.py").exists():
        if str(_root) not in sys.path:
            sys.path.append(str(_root))
        break
    _root = _root.parent

from db_structs import (
    Circle,
    Event,
    EventGroup,
    Location,
    Medium,
    OriginTypes,
    ReliabilityTypes,
    Source,
)

RT, OT = ReliabilityTypes, OriginTypes

PATH_HELPER = Path(__file__).parent
PATH_EVENT_GROUP = PATH_HELPER.parent
PATH_MEDIA = PATH_EVENT_GROUP / "media"


def retrieve_circles(event_name: str) -> list[Circle]:
    """Retrieve circles of given event. In the circle file has not been created, execute the creation script first."""
    circles_json_path = PATH_HELPER / event_name / "circles.json"
    if not circles_json_path.exists():
        print(
            f"Circle file for {event_name} not found, running the creation script ..."
        )
        creation_script_path = PATH_HELPER / event_name / "main.py"
        if not creation_script_path.exists():
            raise FileNotFoundError(
                f"Creation script for {event_name} not found at {creation_script_path}"
            )
        # Import main() from the creation script and execute
        import importlib.util

        spec = importlib.util.spec_from_file_location(
            f"{event_name}.main", creation_script_path
        )
        if spec and spec.loader:
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            if hasattr(module, "main"):
                module.main()

        if not circles_json_path.exists():
            raise FileNotFoundError(
                f"Creation script {creation_script_path} failed to create {circles_json_path}"
            )

    with circles_json_path.open("r", encoding="utf-8") as f:
        circles_raw = json.load(f)
    return [Circle.load_from_json(c) for c in circles_raw]


if __name__ == "__main__":
    events: list[Event] = []
    active_events: list[int | str] = list(range(1, 14 + 1))

    i = 1  # ==== vopara-extra1 ====
    if i in active_events:
        event_name = f"extra{i}"
        print(f"Processing {event_name} ...")
        vopara_index_url = "https://web.archive.org/web/20120309003013/http://ttc.ninja-web.net:80/vo-para/index.html"
        vopara_circle_list_url = "https://web.archive.org/web/20120528192140/http://ttc.ninja-web.net/vo-para/kaga-para_list.htm"

        media_ = [
            Medium(
                "extra01_kaga-para.jpg",
                [Source(vopara_index_url, (RT.Reliable, OT.Official))],
                comments="鏡音PARADISEチラシ絵　　涼 様 （Wonderland）",
            ),
            Medium(
                "extra01_banner.jpg",
                [Source(vopara_index_url, (RT.Reliable, OT.Official))],
            ),
            Medium(
                "extra01_120624_layout.pdf",
                [
                    Source(
                        vopara_circle_list_url,
                        (RT.Reliable, OT.Official),
                    )
                ],
            ),
        ]
        locations = [
            Location(
                iframe_url="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3261.8801606723646!2d136.89817667562141!3d35.15960937276009!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x6003773304255e3f%3A0xd4139c5263a87615!2zSmFwYW4sIOOAkjQ2MC0wMDExIEFpY2hpLCBOYWdveWEsIE5ha2EgV2FyZCwgxYxzdSwgMi1jaMWNbWXiiJIxOSDmhJvnn6XnnIzkuK3lsI_kvIHmpa3npo_npYnkvJrppKg!5e0!3m2!1sen!2sfr!4v1781286925511!5m2!1sen!2sfr",
                description="名古屋中小企業福祉会館６階ホール",
                sources=[
                    Source(
                        vopara_index_url,
                        (ReliabilityTypes.Reliable, OriginTypes.Official),
                    )
                ],
            ),
        ]
        event = Event(
            aliases=[
                "VOCALOID PARADISE 番外編",
                "ボーパラ番外編",
                "VOCALOID PARADISE ExtraEdition",
                "鏡音PARADISE",
                "Kagamine PARADISE",
                "VOCALOID PARADISE 番外編1",
                "ボーパラ番外編1",
                "VOCALOID PARADISE ExtraEdition 1",
            ],
            dates="2012.06.24",
            media=media_,
            sources=[
                Source(
                    f"Date: {vopara_index_url}",
                    (RT.Reliable, OT.Official),
                ),
                Source(
                    f"Participating circles: {vopara_circle_list_url}",
                    (RT.Reliable, OT.Official),
                ),
            ],
            locations=locations,
            comments="This event is 鏡音PARADISE first edition",
            last_edited="2026.06.12",
        )

        # Retrieve circles
        event.circles = retrieve_circles(event_name)
        events.append(event)

    i = 2  # ==== vopara-extra2 ====
    if i in active_events:
        event_name = f"extra{i}"
        print(f"Processing {event_name} ...")
        vopara_index_url = "https://web.archive.org/web/20130220172703/http://ttc.ninja-web.net/vo-para/index.html"
        vopara_circle_list_url = (
            "http://ttc.ninja-web.net/vo-para/vo-para_ex02_list.htm"
        )

        media_ = [
            Medium(
                "extra02_20130220172703_vo-para_ex02.jpg",
                [Source(vopara_index_url, (RT.Reliable, OT.Official))],
                comments="ボーパラ番外編２チラシ絵　　春アキ 様 （速口スペル）",
            ),
            Medium(
                "extra02_20130220172703_banner.gif",
                [Source(vopara_index_url, (RT.Reliable, OT.Official))],
            ),
            Medium(
                "extra02_130623_layout2.pdf",
                [Source(vopara_circle_list_url, (RT.Reliable, OT.Official))],
            ),
        ]
        locations = [
            Location(
                iframe_url="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3261.437129685104!2d136.8818411804513!3d35.17065601254546!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x600376dc4791c681%3A0x862a713c2f107a48!2zSmFwYW4sIOOAkjQ1MC0wMDAyIEFpY2hpLCBOYWdveWEsIE5ha2FtdXJhIFdhcmQsIE1laWVraSwgNC1jaMWNbWXiiJI04oiSMzgg5oSb55-l55yM55Sj5qWt5Yq05YON44K744Oz44K_44O877yI44Km44Kk44Oz44Kv44GC44GE44Gh77yJ!5e0!3m2!1sen!2sfr!4v1781203309542!5m2!1sen!2sfr",
                description="愛知県産業労働センター（ウインクあいち）６階展示場",
                sources=[
                    Source(
                        vopara_index_url,
                        (ReliabilityTypes.Reliable, OriginTypes.Official),
                    )
                ],
            ),
        ]
        event = Event(
            aliases=[
                f"VOCALOID PARADISE 番外編{i}",
                f"ボーパラ番外編{i}",
                f"VOCALOID PARADISE ExtraEdition {i}",
            ],
            dates="2013.06.23",
            media=media_,
            sources=[
                Source(
                    f"Date, sub-events: {vopara_index_url}",
                    (RT.Reliable, OT.Official),
                ),
                Source(
                    f"Participating circles: {vopara_circle_list_url}",
                    (RT.Reliable, OT.Official),
                ),
            ],
            locations=locations,
            comments="Sub-events: 鏡音PARADISE2, KAITO PARADISE,インタネPARADISE",
            last_edited="2026.06.12",
        )

        # Retrieve circles
        event.circles = retrieve_circles(event_name)
        events.append(event)

    i = 3  # ==== vopara-extra3 ====
    if i in active_events:
        event_name = f"extra{i}"
        print(f"Processing {event_name} ...")
        vopara_index_url = None
        vopara_circle_list_url = (
            "http://ttc.ninja-web.net/vo-para/vo-para_ex03_uta-para_list.htm"
        )

        media_ = [
            Medium(
                "extra03_20140716151010_vo-para_ex03.jpg",
                [
                    Source(
                        "https://web.archive.org/web/20140716151010/http://ttc.ninja-web.net/vo-para/vo-para_ex03.jpg",
                        (RT.Reliable, OT.Official),
                    )
                ],
            ),
            Medium(
                "extra03_140629_layout.pdf",
                [Source(vopara_circle_list_url, (RT.Reliable, OT.Official))],
            ),
            # Medium("", [Source("", (RT.Reliable, OT.Official))]),
        ]
        locations = [
            Location(
                iframe_url="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3261.437129685104!2d136.8818411804513!3d35.17065601254546!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x600376dc4791c681%3A0x862a713c2f107a48!2zSmFwYW4sIOOAkjQ1MC0wMDAyIEFpY2hpLCBOYWdveWEsIE5ha2FtdXJhIFdhcmQsIE1laWVraSwgNC1jaMWNbWXiiJI04oiSMzgg5oSb55-l55yM55Sj5qWt5Yq05YON44K744Oz44K_44O877yI44Km44Kk44Oz44Kv44GC44GE44Gh77yJ!5e0!3m2!1sen!2sfr!4v1781203309542!5m2!1sen!2sfr",
                description="愛知県名古屋市熱田区熱田西町1番1号名古屋国際会議場 イベントホール",
                sources=[
                    Source(
                        "https://www.pixiv.net/event_detail.php?event_id=3761",
                        (ReliabilityTypes.Reliable, OriginTypes.Official),
                    )
                ],
            ),
        ]
        event = Event(
            aliases=[
                f"VOCALOID PARADISE 番外編{i}",
                f"ボーパラ番外編{i}",
                f"VOCALOID PARADISE ExtraEdition {i}",
            ],
            dates="2014.06.29",
            media=media_,
            sources=[
                Source(
                    "Date, sub-events: https://www.pixiv.net/event_detail.php?event_id=3761",
                    (RT.Reliable, OT.Official),
                ),
                Source(
                    f"Participating circles: {vopara_circle_list_url}",
                    (RT.Reliable, OT.Official),
                ),
            ],
            locations=locations,
            comments="Sub-events: 鏡音PARADISE3, KAITO PARADISE 2, MEIKO PARADISE インタネPARADISE2\nSimultaneous with UTAU PARADISE, 刀剣の祭典.",
            last_edited="2026.06.12",
        )

        # Retrieve circles
        event.circles = retrieve_circles(event_name)
        events.append(event)

    i = 4  # ==== vopara-extra4 ====
    if i in active_events:
        event_name = f"extra{i}"
        print(f"Processing {event_name} ...")
        vopara_index_url = "https://web.archive.org/web/20150415155731/http://ttc.ninja-web.net/vo-para/schedule.htm"
        vopara_circle_list_url = "https://web.archive.org/web/20150311190054/http://ttc.ninja-web.net/vp-ex/vpex4-up2_list.htm"

        media_ = [
            Medium(
                "extra04_20150308104028967.jpg",
                [
                    Source(
                        "https://hatsunemiku1006.blog.fc2.com/blog-entry-984.html",
                        (RT.Likely, OT.External),
                    )
                ],
            ),
            Medium(
                "extra04_150614_layout.pdf",
                [Source(vopara_circle_list_url, (RT.Reliable, OT.Official))],
            ),
            # Medium("", [Source("", (RT.Reliable, OT.Official))]),
        ]
        locations = [
            Location(
                iframe_url="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3263.000972522528!2d136.8957839758592!3d35.13164927276959!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x600379fe92208121%3A0xc830505a7700eaa6!2sNagoya%20Congress%20Center!5e0!3m2!1sen!2sfr!4v1781211470110!5m2!1sen!2sfr",
                description="名古屋国際会議場 イベントホール",
                sources=[
                    Source(
                        vopara_index_url,
                        (ReliabilityTypes.Reliable, OriginTypes.Official),
                    )
                ],
            ),
        ]
        event = Event(
            aliases=[
                f"VOCALOID PARADISE 番外編{i}",
                f"ボーパラ番外編{i}",
                f"VOCALOID PARADISE ExtraEdition {i}",
            ],
            dates="2015.06.14",
            media=media_,
            sources=[
                Source(
                    f"Date, sub-events: {vopara_index_url}",
                    (RT.Reliable, OT.Official),
                ),
                Source(
                    f"Participating circles: {vopara_circle_list_url}",
                    (RT.Reliable, OT.Official),
                ),
            ],
            locations=locations,
            comments="Sub-events: 鏡音PARADISE4, KAITO PARADISE 3, MEIKO PARADISE 2, がくぽPARADISE, GUMI PARADISE, GUMIYA PARADISE\nSimultaneous with UTAU PARADISE 2.",
            last_edited="2026.06.12",
        )

        # Retrieve circles
        event.circles = retrieve_circles(event_name)
        events.append(event)

    i = 5  # ==== vopara-extra5 ====
    if i in active_events:
        event_name = f"extra{i}"
        print(f"Processing {event_name} ...")
        vopara_index_url = (
            "https://web.archive.org/web/20151230230959/http://ttc.ninja-web.net/vp-ex/"
        )
        vopara_circle_list_url = "http://ttc.ninja-web.net/vp-ex/vpex5-up3_list.htm"

        media_ = [
            Medium(
                "extra05_20151230230959_vpex05.jpg",
                [
                    Source(
                        "https://web.archive.org/web/20151230230959/http://ttc.ninja-web.net/vp-ex/",
                        (RT.Reliable, OT.Official),
                    )
                ],
                comments="チラシ絵：yoku様（かがみね茶）",
            ),
            Medium(
                "extra05_160612_layout.pdf",
                [Source(vopara_index_url, (RT.Reliable, OT.Official))],
            ),
            Medium(
                "extra05_160612_circlelist.pdf",
                [Source(vopara_index_url, (RT.Reliable, OT.Official))],
            ),
        ]
        locations = [
            Location(
                iframe_url="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3263.000972522528!2d136.8957839758592!3d35.13164927276959!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x600379fe92208121%3A0xc830505a7700eaa6!2sNagoya%20Congress%20Center!5e0!3m2!1sen!2sfr!4v1781211470110!5m2!1sen!2sfr",
                description="名古屋国際会議場 イベントホール",
                sources=[
                    Source(
                        vopara_index_url,
                        (ReliabilityTypes.Reliable, OriginTypes.Official),
                    )
                ],
            ),
        ]
        event = Event(
            aliases=[
                f"VOCALOID PARADISE 番外編{i}",
                f"ボーパラ番外編{i}",
                f"VOCALOID PARADISE ExtraEdition {i}",
            ],
            dates="2016.06.12",
            media=media_,
            sources=[
                Source(
                    f"Date: {vopara_index_url}",
                    (RT.Reliable, OT.Official),
                ),
                Source(
                    "Participating circles: medium extra05_160612_circlelist.pdf",
                    (RT.Reliable, OT.Official),
                ),
            ],
            locations=locations,
            comments="鏡音PARADISE5, KAITO PARADISE 4, MEIKO PARADISE 3, がくぽ PARADISE 2\nSimultaneous with UTAU PARADISE 3, 刀剣の祭典2, 鯰尾の祭典, 骨喰の祭典, 物吉の祭典.",
            last_edited="2026.06.12",
        )

        # Retrieve circles
        event.circles = retrieve_circles(event_name)
        events.append(event)

    i = 6  # ==== vopara-extra6 ====
    if i in active_events:
        event_name = f"extra{i}"
        print(f"Processing {event_name} ...")
        vopara_index_url = (
            "https://web.archive.org/web/20161226044336/http://ttc.ninja-web.net/vp-ex/"
        )
        vopara_circle_list_url = "http://ttc.ninja-web.net/vp-ex/vpex6-up4_list.htm"

        media_ = [
            Medium(
                "extra06_336564-75095.jpg",
                [
                    Source(
                        "https://myfigurecollection.net/entry/336564",
                        (RT.Likely, OT.External),
                    )
                ],
            ),
            Medium(
                "extra06_170618_layout.pdf",
                [Source(vopara_circle_list_url, (RT.Reliable, OT.Official))],
            ),
            # Medium("", [Source("", (RT.Reliable, OT.Official))]),
        ]
        locations = [
            Location(
                iframe_url="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3263.000972522528!2d136.8957839758592!3d35.13164927276959!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x600379fe92208121%3A0xc830505a7700eaa6!2sNagoya%20Congress%20Center!5e0!3m2!1sen!2sfr!4v1781211470110!5m2!1sen!2sfr",
                description="名古屋国際会議場 イベントホール",
                sources=[
                    Source(
                        vopara_index_url,
                        (ReliabilityTypes.Reliable, OriginTypes.Official),
                    )
                ],
            ),
        ]
        event = Event(
            aliases=[
                f"VOCALOID PARADISE 番外編{i}",
                f"ボーパラ番外編{i}",
                f"VOCALOID PARADISE ExtraEdition {i}",
            ],
            dates="2017.06.18",
            media=media_,
            sources=[
                Source(
                    f"Date: {vopara_index_url}",
                    (RT.Reliable, OT.Official),
                ),
                Source(
                    f"Participating circles: {vopara_circle_list_url}",
                    (RT.Reliable, OT.Official),
                ),
            ],
            locations=locations,
            comments="Sub-events: 鏡音PARADISE6, KAITO PARADISE 5, MEIKO PARADISE 4\nSimultaneous with UTAU PARADISE 4, 刀剣の祭典3, 鯰尾の祭典2, 骨喰の祭典2, 一期一振の祭典",
            last_edited="2026.06.12",
        )

        # Retrieve circles
        event.circles = retrieve_circles(event_name)
        events.append(event)

    i = 7   # ==== vopara-extra7 ====
    if i in active_events:
        event_name = f"extra{i}"
        print(f"Processing {event_name} ...")
        vopara_index_url = "http://ttc.ninja-web.net/vp-ex/vpex7-up5_list.htm"
        vopara_circle_list_url = "http://ttc.ninja-web.net/vp-ex/vpex7-up5_list.htm"

        media_ = [
            Medium("extra07_180701_layout.pdf", [Source(vopara_index_url, (RT.Reliable, OT.Official))]),
            # Medium("", [Source("", (RT.Reliable, OT.Official))]),
            # Medium("", [Source("", (RT.Reliable, OT.Official))]),
        ]
        locations = [
            Location(
                iframe_url="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3263.000972522528!2d136.8957839758592!3d35.13164927276959!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x600379fe92208121%3A0xc830505a7700eaa6!2sNagoya%20Congress%20Center!5e0!3m2!1sen!2sfr!4v1781211470110!5m2!1sen!2sfr",
                description="名古屋国際会議場 イベントホール",
                sources=[
                    Source(
                        vopara_index_url,
                        (ReliabilityTypes.Reliable, OriginTypes.Official),
                    )
                ],
            ),
        ]
        event = Event(
            aliases=[
                f"VOCALOID PARADISE 番外編{i}",
                f"ボーパラ番外編{i}",
                f"VOCALOID PARADISE ExtraEdition {i}",
            ],
            dates="2018.07.01",
            media=media_,
            sources=[
                Source(
                    f"Date: {vopara_index_url}",
                    (RT.Reliable, OT.Official),
                ),
                Source(
                    f"Participating circles: {vopara_circle_list_url}",
                    (RT.Reliable, OT.Official),
                ),
            ],
            locations=locations,
            comments="Sub-events: 鏡音PARADISE7, KAITO PARADISE 6, MEIKO PARADISE 5, がくぽPARADISE3\nSimultaneous with UTAU PARADISE 5, 刀剣の祭典4, 鯰尾・骨喰の祭典3, 一期一振の祭典2, 三日月宗近の祭典",
            last_edited="2026.06.12",
        )

        # Retrieve circles
        event.circles = retrieve_circles(event_name)
        events.append(event)

    i = 8  # ==== vopara-extra8 ====
    if i in active_events:
        event_name = f"extra{i}"
        print(f"Processing {event_name} ...")
        vopara_index_url = "https://web.archive.org/web/20190204013751/http://ttc.ninja-web.net/vp-ex/"
        vopara_circle_list_url = "http://ttc.ninja-web.net/nagoya-doujin-fes/circle_list2019.htm"

        media_ = [
            Medium("extra08_190519_circle-list.pdf", [Source(vopara_circle_list_url, (RT.Reliable, OT.Official))]),
            Medium("extra08_190519_circle-list2.pdf", [Source(vopara_circle_list_url, (RT.Reliable, OT.Official))]),
            # Medium("", [Source("", (RT.Reliable, OT.Official))]),
        ]
        locations = [
            Location(
                iframe_url="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3263.000972522528!2d136.8957839758592!3d35.13164927276959!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x600379fe92208121%3A0xc830505a7700eaa6!2sNagoya%20Congress%20Center!5e0!3m2!1sen!2sfr!4v1781211470110!5m2!1sen!2sfr",
                description="名古屋国際会議場 イベントホール",
                sources=[
                    Source(
                        vopara_index_url,
                        (ReliabilityTypes.Reliable, OriginTypes.Official),
                    )
                ],
            ),
        ]
        event = Event(
            aliases=[
                f"VOCALOID PARADISE 番外編{i}",
                f"ボーパラ番外編{i}",
                f"VOCALOID PARADISE ExtraEdition {i}",
            ],
            dates="2019.05.19",
            media=media_,
            sources=[
                Source(
                    f"Date: {vopara_index_url}",
                    (RT.Reliable, OT.Official),
                ),
                Source(
                    f"Participating circles: {vopara_circle_list_url}",
                    (RT.Reliable, OT.Official),
                ),
            ],
            locations=locations,
            comments="Sub-events: 鏡音PARADISE8, KAITO PARADISE 7, MEIKO PARADISE 6, カイメイPARADISE（KAITO×MEIKO）, GUMI PARADISE 2（GUMI生誕10周年記念）\nSimultaneous with UTAU PARADISE 6, 刀剣の祭典5, 鯰尾・骨喰の祭典4, 一期一振の祭典3, 三日月宗近の祭典2, 千年クエスト, フラワーナイトガーデン",
            last_edited="2026.06.13",
        )

        # Retrieve circles
        event.circles = retrieve_circles(event_name)
        events.append(event)

    # ==== event group ====
    media = [
        Medium("eg_banner.jpg",
               [Source("http://ttc.ninja-web.net/vp-ex/", (RT.Reliable, OT.Official))]),
        Medium("eg_banner2.jpg",
               [Source("http://ttc.ninja-web.net/vp-ex/", (RT.Reliable, OT.Official))]),
        Medium("eg_banner3.jpg",
               [Source("http://ttc.ninja-web.net/vp-ex/", (RT.Reliable, OT.Official))]),
        Medium("eg_banner4.jpg",
               [Source("http://ttc.ninja-web.net/vp-ex/", (RT.Reliable, OT.Official))]),
        # Medium("",
        #        [Source("", (RT.Reliable, OT.Official))]),
        # Medium("",
        #        [Source("", (RT.Reliable, OT.Official))]),
        # Medium("",
        #        [Source("", (RT.Reliable, OT.Official))]),
    ]
    links = ["http://ttc.ninja-web.net/vp-ex/"]

    event_group = EventGroup(
        aliases=[
                "VOCALOID PARADISE 番外編",
                "ボーパラ番外編",
                "VOCALOID PARADISE ExtraEdition",
                "VOCALOID PARADISE Bangaihen",
                "VO-PARA Bangaihen",
        ],
        events=events,
        media=media,
        links=links,
        sources=[
            # Source(
            #     "",
            #     (ReliabilityTypes.Reliable, OriginTypes.Official),
            # ),
        ],
        # comments=None,
        description="Features several sub-events, such as 鏡音PARADISE, KAITO PARADISE, MEIKO PARADISE, がくぽPARADISE, GUMI PARADISE, GUMIYA PARADISE, インタネPARADISE.",
        last_edited="2026.06.13",
    )

    print(f"Saving {Path(__file__).stem} database...")
    event_group.save(PATH_EVENT_GROUP, indent=None)
    print("Done")
