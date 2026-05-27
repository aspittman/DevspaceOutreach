import argparse
from niches.loader import load_niche_config
from pipeline import run_pipeline


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--niche", required=True)
    parser.add_argument("--location", default="utah")
    args = parser.parse_args()

    niche_config = load_niche_config(args.niche)

    run_pipeline(
        niche_config=niche_config,
        location=args.location
    )


if __name__ == "__main__":
    main()