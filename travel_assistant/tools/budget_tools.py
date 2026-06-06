def estimate_trip_budget(destination: str, days: int, daily_budget_usd: float) -> dict:
    """Estimate a basic travel budget.

    Args:
        destination: Travel destination.
        days: Number of travel days.
        daily_budget_usd: Estimated budget per day in US dollars.

    Returns:
        Dictionary with budget calculation details.
    """
    if days <= 0:
        return {
            "status": "error",
            "message": "The number of days must be greater than zero.",
        }

    if daily_budget_usd <= 0:
        return {
            "status": "error",
            "message": "The daily budget must be greater than zero.",
        }

    total = days * daily_budget_usd

    # Simple breakdown (naive): lodging 40%, food 30%, transport 20%, activities 10%
    lodging = round(total * 0.4, 2)
    food = round(total * 0.3, 2)
    transport = round(total * 0.2, 2)
    activities = round(total * 0.1, 2)

    return {
        "status": "success",
        "destination": destination,
        "days": days,
        "daily_budget_usd": daily_budget_usd,
        "estimated_total_usd": total,
        "breakdown": {
            "lodging_usd": lodging,
            "food_usd": food,
            "transport_usd": transport,
            "activities_usd": activities,
        },
    }
