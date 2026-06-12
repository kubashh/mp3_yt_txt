import argparse
import os
from linksFromYT import linksFromYTChanel
from lib.consts import Config


# Api
def linksFromYTCli(config: Config):
    config.links = linksFromYTChanel(config.channel, config.links_path)


# Cli
def cli():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--outdir",
        help="Output directory",
        default="./dist"
    )
    parser.add_argument(
        "--channel",
        help="YouTube channel URL",
    )
    parser.add_argument(
        "--quality",
        choices=["good", "better", "best"],
        default="good",
        help="Output quality"
    )
    parser.add_argument(
        "--clear",
        help="Clear outdir before downloading",
    )

    args = parser.parse_args()

    config = Config({
        "channel": args.channel,
        "outdir": args.outdir,
        "links_path": os.path.join(args.outdir, "links"),
        "videos_dir": os.path.join(args.outdir, "videos"),
        "audio_quality": args.quality
    })

    os.makedirs(os.path.dirname(config.outdir), exist_ok=True)

    # Fetch all video links from channel and save to file
    if config.channel:
        linksFromYTCli(config)

    # Download mp3 from links
    # First check how many mp3 files are already downloaded (create data.js file)
    if config.audio_quality:
        print(f"Selected quality: {config.audio_quality}")


if __name__ == "__main__":
    cli()
