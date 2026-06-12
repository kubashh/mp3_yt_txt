from typing import TypedDict


class ConfigProps(TypedDict):
    channel: str
    outdir: str
    links_path: str
    videos_dir: str
    audio_quality: str


class Config():
    channel: str
    outdir: str
    links_path: str
    videos_dir: str
    audio_quality: str
    links: list[str]

    def __init__(self, config: ConfigProps):
        self.channel = config["channel"]
        self.outdir = config["outdir"]
        self.links_path = config["links_path"]
        self.videos_dir = config["videos_dir"]  
        self.audio_quality = config["audio_quality"]
        self.links = []
