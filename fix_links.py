import os

files = [f for f in os.listdir('.') if f.endswith('.html')]

for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Fix company links
    old_links = '''        <ul class="company-links">
          <li><a href="#home">About Stackly</a></li>
          <li><a href="#blogs">Our Blog</a></li>
          <li><a href="#testimonials">Our Team</a></li>
          <li><a href="#testimonials">Clients</a></li>
          <li><a href="#booking">Contact</a></li>
        </ul>'''
        
    new_links = '''        <ul class="company-links">
          <li><a href="index.html#home">About Stackly</a></li>
          <li><a href="blog.html">Our Blog</a></li>
          <li><a href="index.html#team">Our Team</a></li>
          <li><a href="clients.html">Clients</a></li>
          <li><a href="booking.html">Contact</a></li>
        </ul>'''
    
    content = content.replace(old_links, new_links)
    
    # Fix nav link for blogs.html -> blog.html
    content = content.replace('<a href="blogs.html">Blogs</a>', '<a href="blog.html">Blogs</a>')
    
    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)
print("Done")
