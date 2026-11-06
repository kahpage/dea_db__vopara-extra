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
    disabled_events: list[int | str] = []

    i = 1  # ==== vopara-extra1 ====
    if i not in disabled_events:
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
                coordinates=(35.1590924, 136.9298891),
                address="2 Chome-6-3 Fukiage, Chikusa Ward, Nagoya, Aichi 464-0856, Japan",
                description="名古屋中小企業福祉会館６階ホール",
                sources=[
                    Source(
                        vopara_index_url,
                        (ReliabilityTypes.Reliable, OriginTypes.Official),
                    )
                ],
                # comments=None,
                imageUrl="https://lh3.googleusercontent.com/gps-cs-s/AHRPTWkq7ADwtY0_LzlU3mk0DFlmJeNo1bo9bpZ2vqyiopbdHLCB4zA_pSkSpa9YKGQsJgPRhkx6a0R8e8OPBlstCq-5saYTJ5-avtnX6fZR-cI6YHIZgV7pYeOLMsw_PDlSU2wW-9f9=s0?imgmax=0",
                url="https://maps.app.goo.gl/5QerDbUB3hz5Xcjq9",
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
    if i not in disabled_events:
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
                coordinates=(35.1708859, 136.8837218),
                address="4-chōme-4-38 Meieki, Nakamura Ward, Nagoya, Aichi 450-0002, Japan",
                description="愛知県産業労働センター（ウインクあいち）６階展示場",
                sources=[
                    Source(
                        vopara_index_url,
                        (ReliabilityTypes.Reliable, OriginTypes.Official),
                    )
                ],
                # comments=None,
                imageUrl="https://streetviewpixels-pa.googleapis.com/v1/thumbnail?output=thumbnail&cb_client=maps_sv.tactile.gps&panoid=plEI7dd2WTUE58egOJKX3g&w=1177&h=1300&yaw=170&pitch=-40",
                url="https://maps.app.goo.gl/6F2N7Dtys66bRMQQ9",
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
    if i not in disabled_events:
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
                coordinates=(35.1708859, 136.8837218),
                address="4-chōme-4-38 Meieki, Nakamura Ward, Nagoya, Aichi 450-0002, Japan",
                description="愛知県名古屋市熱田区熱田西町1番1号名古屋国際会議場 イベントホール",
                sources=[
                    Source(
                        "https://www.pixiv.net/event_detail.php?event_id=3761",
                        (ReliabilityTypes.Reliable, OriginTypes.Official),
                    )
                ],
                # comments=None,
                imageUrl="https://streetviewpixels-pa.googleapis.com/v1/thumbnail?output=thumbnail&cb_client=maps_sv.tactile.gps&panoid=plEI7dd2WTUE58egOJKX3g&w=1177&h=1300&yaw=170&pitch=-40",
                url="https://maps.app.goo.gl/6F2N7Dtys66bRMQQ9",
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
    if i not in disabled_events:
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
                coordinates=(35.1316493, 136.895784),
                address="1-1 Atsuta Nishimachi, Atsuta Ward, Nagoya, Aichi 456-0036, Japan",
                description="名古屋国際会議場 イベントホール",
                sources=[
                    Source(
                        vopara_index_url,
                        (ReliabilityTypes.Reliable, OriginTypes.Official),
                    )
                ],
                # comments=None,
                imageUrl="https://lh3.googleusercontent.com/gps-cs-s/AHRPTWktkJOUF1Dj75m5uf1NOu4f4ZSJqePSniPmQ-lFQLZKHHxYlMXIXqwIYRDL1Pz6uwvqNAVoxKFi8CsA2ShNX_STmUZUEoRQOhzKg37OkNQAgQS_TmjI_P2eocrZPK8YLDcj5hIMRA=s0?imgmax=0",
                url="https://maps.app.goo.gl/ZKEKnswpsBoZELkp6",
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
    if i not in disabled_events:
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
                coordinates=(35.1316493, 136.895784),
                address="1-1 Atsuta Nishimachi, Atsuta Ward, Nagoya, Aichi 456-0036, Japan",
                description="名古屋国際会議場 イベントホール",
                sources=[
                    Source(
                        vopara_index_url,
                        (ReliabilityTypes.Reliable, OriginTypes.Official),
                    )
                ],
                # comments=None,
                imageUrl="https://lh3.googleusercontent.com/gps-cs-s/AHRPTWktkJOUF1Dj75m5uf1NOu4f4ZSJqePSniPmQ-lFQLZKHHxYlMXIXqwIYRDL1Pz6uwvqNAVoxKFi8CsA2ShNX_STmUZUEoRQOhzKg37OkNQAgQS_TmjI_P2eocrZPK8YLDcj5hIMRA=s0?imgmax=0",
                url="https://maps.app.goo.gl/ZKEKnswpsBoZELkp6",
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
    if i not in disabled_events:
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
                coordinates=(35.1316493, 136.895784),
                address="1-1 Atsuta Nishimachi, Atsuta Ward, Nagoya, Aichi 456-0036, Japan",
                description="名古屋国際会議場 イベントホール",
                sources=[
                    Source(
                        vopara_index_url,
                        (ReliabilityTypes.Reliable, OriginTypes.Official),
                    )
                ],
                # comments=None,
                imageUrl="https://lh3.googleusercontent.com/gps-cs-s/AHRPTWktkJOUF1Dj75m5uf1NOu4f4ZSJqePSniPmQ-lFQLZKHHxYlMXIXqwIYRDL1Pz6uwvqNAVoxKFi8CsA2ShNX_STmUZUEoRQOhzKg37OkNQAgQS_TmjI_P2eocrZPK8YLDcj5hIMRA=s0?imgmax=0",
                url="https://maps.app.goo.gl/ZKEKnswpsBoZELkp6",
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
    if i not in disabled_events:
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
                coordinates=(35.1316493, 136.895784),
                address="1-1 Atsuta Nishimachi, Atsuta Ward, Nagoya, Aichi 456-0036, Japan",
                description="名古屋国際会議場 イベントホール",
                sources=[
                    Source(
                        vopara_index_url,
                        (ReliabilityTypes.Reliable, OriginTypes.Official),
                    )
                ],
                # comments=None,
                imageUrl="https://lh3.googleusercontent.com/gps-cs-s/AHRPTWktkJOUF1Dj75m5uf1NOu4f4ZSJqePSniPmQ-lFQLZKHHxYlMXIXqwIYRDL1Pz6uwvqNAVoxKFi8CsA2ShNX_STmUZUEoRQOhzKg37OkNQAgQS_TmjI_P2eocrZPK8YLDcj5hIMRA=s0?imgmax=0",
                url="https://maps.app.goo.gl/ZKEKnswpsBoZELkp6",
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
    if i not in disabled_events:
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
                coordinates=(35.1316493, 136.895784),
                address="1-1 Atsuta Nishimachi, Atsuta Ward, Nagoya, Aichi 456-0036, Japan",
                description="名古屋国際会議場 イベントホール",
                sources=[
                    Source(
                        vopara_index_url,
                        (ReliabilityTypes.Reliable, OriginTypes.Official),
                    )
                ],
                # comments=None,
                imageUrl="https://lh3.googleusercontent.com/gps-cs-s/AHRPTWktkJOUF1Dj75m5uf1NOu4f4ZSJqePSniPmQ-lFQLZKHHxYlMXIXqwIYRDL1Pz6uwvqNAVoxKFi8CsA2ShNX_STmUZUEoRQOhzKg37OkNQAgQS_TmjI_P2eocrZPK8YLDcj5hIMRA=s0?imgmax=0",
                url="https://maps.app.goo.gl/ZKEKnswpsBoZELkp6",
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

    # Check for missing media files and unreferenced media files
    media = [m for e in event_group.events for m in e.media or []] + (event_group.media or [])
    for m in media:
        if m.path.startswith(("http://", "https://")):
            continue
        p = PATH_MEDIA / m.path
        if not p.exists():
            print(f"Warning: Medium file not found: {p}")

    referenced = {m.path for m in media}
    for p in PATH_MEDIA.rglob("*"):
        if p.is_file() and p.relative_to(PATH_MEDIA).as_posix() not in referenced:
            print(f"Warning: Media file not referenced in event group: {p}")

    print(f"Saving {Path(__file__).stem} database...")
    event_group.save(PATH_EVENT_GROUP, indent=None)
    print("Done")
