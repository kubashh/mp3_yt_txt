import argparse
import os
import shutil
from lib.consts import Config
from lib.util import saveJson, readJson
from linksFromYT import linksFromYTChanel
# from yt2mp3list import yt2mp3list

# Cli
def cli():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "-o", "--outdir",
        help="Output directory",
        default="./dist",
    )
    parser.add_argument(
        "-c", "--channel",
        help="YouTube channel URL",
    )
    parser.add_argument(
        "-q", "--quality",
        choices=["good", "better", "best"],
        default="good",
        help="Output quality",
    )
    parser.add_argument(
        "--continue",
        help="Continue downloading from where it left off",
        action="store_true",
    )
    parser.add_argument(
        "--refetch",
        help="Download evrything from zero",
        action="store_true",
    )
    parser.add_argument(
        "--clear",
        help="Clear outdir before downloading",
        action="store_true",
    )

    args = parser.parse_args()

    if getattr(args, "continue"):
        configArgs = readJson(os.path.join(args.outdir, "cached_info.json"))
        print(configArgs)
        config = Config(configArgs)
        print("Continue flag is not implemented yet. Exiting.")
        exit()

    configArgs = {
        "channel": args.channel,
        "outdir": args.outdir,
        "quality": args.quality,
    }

    config = Config(configArgs)

    # Clear outdir if --clear flag is set
    if args.clear:
        shutil.rmtree(config.outdir, ignore_errors=True)

    # Setup
    # Make distdir if not exists
    os.makedirs(os.path.dirname(config.outdir), exist_ok=True)

    # Cache options
    saveJson(config.chached_info_path, configArgs)

    # Fetch all video links from channel and save to file
    if config.channel:
        linksFromYTChanel(config)

    # # TODO Download mp3 from links
    # # First check how many mp3 files are already downloaded (create data.js file)
    # if config.audio_quality:
    #     yt2mp3list(config)


if __name__ == "__main__":
    cli()
