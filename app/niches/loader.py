def load_niche_config(niche_name: str):
    if niche_name == "plumbing":
        from niches.plumbing import CONFIG
        return CONFIG

    if niche_name == "dental":
        from niches.dental import CONFIG
        return CONFIG

    if niche_name in ["chiropractic", "chiropractor", "chiropractors"]:
        from niches.chiropractic import CONFIG
        return CONFIG
    
    raise ValueError(f"Unknown niche: {niche_name}")