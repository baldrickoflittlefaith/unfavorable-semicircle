P='./'
s=open(P+'checks/missing-videos/season_gaps.py').read(); open('old.py','w').write(s)
a='    rows.sort(key=lambda row: int(row["order"]))\n'; assert s.count(a)==1
b='''    import datetime
    with open(LISTED, encoding="utf-8", newline="") as file:
        listed = {row["youtube_id"]: datetime.datetime.strptime(
            row["upload_time_as_listed"][:19], "%Y-%m-%d %H:%M:%S").replace(
            tzinfo=datetime.timezone.utc).timestamp() for row in csv.DictReader(file, delimiter="\\t")}
    late = 4 if wanted in ("15", "16", "17") else 6

    def clocks(row):
        stored, public = int(row["time_utc_epoch"]), listed[row["youtube_id"]]
        return min(stored, public - late), stored, public
    rows.sort(key=clocks)
'''
s=s.replace(a,b).replace('COPIES = 20  ','LISTED = "'+P+'sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv"\nCOPIES = 20  ')
assert 'LISTED = ' in s
open('new.py','w').write(s)
