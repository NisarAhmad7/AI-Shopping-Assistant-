
"""
Reviews API — reads from the `reviews` table in store.db and returns
aggregated rating information for products.
"""

import sqlite3
import os
import logging
from pathlib import Path


logger = logging.getLogger(__name__)

DB_PATH = Path(__file__).resolve().parent.parent / "store.db"

logger.info("Reviews API module initialized.")


def get_product_rating(product_id: int) -> dict:
    """Return average rating and review count for a single product."""

    logger.info("Retrieving rating for product ID: %s", product_id)

    conn = None

    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute(
            "SELECT AVG(rating), COUNT(*) FROM reviews WHERE product_id = ?",
            (product_id,),
        )

        row = cursor.fetchone()

        avg = round(row[0], 2) if row and row[0] is not None else 0.0
        count = row[1] if row else 0

        result = {
            "product_id": product_id,
            "average_rating": avg,
            "review_count": count,
        }

        logger.info(
            "Rating retrieved successfully. Product ID: %s, Average: %.2f, Reviews: %d",
            product_id,
            avg,
            count,
        )

        return result

    except sqlite3.Error:
        logger.exception("Database error while retrieving rating for product ID: %s", product_id)
        raise

    finally:
        if conn:
            conn.close()


def get_ratings_for_products(product_ids: list[int]) -> list[dict]:
    """Return ratings for a list of product IDs."""

    if not product_ids:
        logger.warning("Batch rating request received with an empty product ID list.")
        return []

    logger.info("Batch rating retrieval started. Products requested: %d", len(product_ids))

    conn = None

    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        placeholders = ",".join("?" * len(product_ids))

        cursor.execute(
            f"""
            SELECT product_id, AVG(rating), COUNT(*)
            FROM reviews
            WHERE product_id IN ({placeholders})
            GROUP BY product_id
            """,
            product_ids,
        )

        rows = cursor.fetchall()

        ratings_map = {
            r[0]: {
                "average_rating": round(r[1], 2),
                "review_count": r[2],
            }
            for r in rows
        }

        results = [
            {
                "product_id": pid,
                "average_rating": ratings_map.get(pid, {}).get("average_rating", 0.0),
                "review_count": ratings_map.get(pid, {}).get("review_count", 0),
            }
            for pid in product_ids
        ]

        logger.info(
            "Batch rating retrieval completed. Requested: %d, Found with reviews: %d",
            len(product_ids),
            len(rows),
        )

        return results

    except sqlite3.Error:
        logger.exception("Database error during batch rating retrieval.")
        raise

    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    logger.info("Running Reviews API standalone tests.")

    try:
        # Single product
        result = get_product_rating(1)

        print("Single product rating:")
        print(
            f"  Product {result['product_id']}: "
            f"{result['average_rating']} stars "
            f"({result['review_count']} reviews)"
        )

        # Multiple products
        print("\nBatch ratings:")

        results = get_ratings_for_products([1, 3, 5, 7])

        for r in results:
            print(
                f"  Product {r['product_id']}: "
                f"{r['average_rating']} stars "
                f"({r['review_count']} reviews)"
            )

        logger.info("Reviews API standalone tests completed successfully.")

    except Exception:
        logger.exception("Reviews API standalone tests failed.")
        raise
