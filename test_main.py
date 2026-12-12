import unittest

import pandas as pd

from main import clean, parse_page

SAMPLE_HTML = """
<ol>
  <article class="product_pod">
    <p class="star-rating Three"></p>
    <h3><a href="a-light-in-the-attic_1000/index.html" title="A Light in the Attic">A Light in the ...</a></h3>
    <div class="product_price">
      <p class="price_color">£51.77</p>
      <p class="instock availability"><i class="icon-ok"></i>
          In stock
      </p>
    </div>
  </article>
  <article class="product_pod">
    <p class="star-rating One"></p>
    <h3><a href="tipping-the-velvet_999/index.html" title="Tipping the Velvet">Tipping the Velvet</a></h3>
    <div class="product_price">
      <p class="price_color">Â£53.74</p>
      <p class="instock availability">In stock</p>
    </div>
  </article>
</ol>
"""


class ScraperTests(unittest.TestCase):
    def test_parse_page_extracts_every_book(self):
        books = parse_page(SAMPLE_HTML)
        self.assertEqual(len(books), 2)
        self.assertEqual(books[0]["Title"], "A Light in the Attic")
        self.assertEqual(books[0]["Availability"], "In stock")
        self.assertEqual(books[1]["Rating"], "One")

    def test_clean_converts_price_and_rating(self):
        df = clean(pd.DataFrame(parse_page(SAMPLE_HTML)))
        self.assertEqual(df["Price"].tolist(), [51.77, 53.74])
        self.assertEqual(df["Rating"].tolist(), [3, 1])


if __name__ == "__main__":
    unittest.main()
