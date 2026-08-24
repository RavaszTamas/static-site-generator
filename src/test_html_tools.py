

import unittest

from html_tools import extract_title


class TestHtmlTools(unittest.TestCase):
    
    def test_extract_title(self):
        
        title = extract_title("# Appleton")
        
        self.assertEqual(title, "Appleton")
        
        title = extract_title('''
## Appleton
# Jojo

''')
        
        self.assertEqual(title, "Jojo")
        
        
        
        with self.assertRaises(ValueError):
            extract_title("""
sa dassa dasd a


```
asdasdas

```

- a
- b
- c
                          """)