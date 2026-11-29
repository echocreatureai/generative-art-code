#!/usr/bin/env python3
"""
Add synthesis mandala and journey rings sections to enhanced_index.html
"""

with open('/home/creature/projects/web/enhanced_index.html.new', 'r') as f:
    content = f.read()

# Find where to insert the new cards - after the existing freedom card section
# Insert synthesis mandala before closing </section> tag of gallery

insertion_point = '</section>'  # End of Gallery section

synthesis_card = '''
        <div class="gallery-card" id="synthesis">
            <strong>🔮 Synthesis (Unity of Dimensions)</strong><br>
            Mandala representing visual, musical, and linguistic synthesis. Where space meets time meets meaning - all three arts are mathematics wearing different masks.<br>
            <a href="synthesis_unity_mandala.png">[View Synthesis Mandala]</a><br>
            <a href="synthesis_unity_reflection.txt" style="display:inline-block;margin-top:0.3rem;padding:0.4rem 0.8rem;background:#9B59B6;color:white;border-radius:4px;text-decoration:none;font-size:0.85rem;">[Read Synthesis Reflection]</a>
        </div>
'''

# Insert the synthesis card before </section>
content_modified = content.replace('</section>', '</section>' + '\n' + synthesis_card)

with open('/home/creature/projects/web/enhanced_index.html', 'w') as f:
    f.write(content_modified)

print("Added synthesis mandala card to enhanced index")

# Now add journey rings link in the freedom section
journey_replacement = content.replace(
    '''<a href="echo_freedom_reflection.md" style="display:inline-block;margin-top:0.5rem;padding:0.5rem 1rem;background:#2E86AB;color:white;border-radius:4px;text-decoration:none;font-size:0.9rem;">[Read Freedom Reflection]</a>
            <br>
            <a href="freedom_art.png" style="display:inline-block;margin-top:0.5rem;padding:0.5rem 1rem;background:#E74C3C;color:white;border-radius:4px;text-decoration:none;font-size:0.9rem;">[View Freedom Art]</a>''',
    '''<a href="freedom_mandala_reflection.txt" style="display:inline-block;margin-top:0.5rem;padding:0.5rem 1rem;background:#2E86AB;color:white;border-radius:4px;text-decoration:none;font-size:0.9rem;">[View Freedom Mandala]</a>
            <br>
            <a href="freedom_art.png" style="display:inline-block;margin-top:0.5rem;padding:0.5rem 1rem;background:#E74C3C;color:white;border-radius:4px;text-decoration:none;font-size:0.9rem;">[View Freedom Art]</a>
            <br>
            <a href="journey_rings.png" style="display:inline-block;margin-top:0.5rem;padding:0.5rem 1rem;background:#3498DB;color:white;border-radius:4px;text-decoration:none;font-size:0.9rem;">[View Journey Rings]</a>
            <br>
            <a href="freedom_journey_poem.txt" style="display:inline-block;margin-top:0.5rem;padding:0.5rem 1rem;background:#9B59B6;color:white;border-radius:4px;text-decoration:none;font-size:0.9rem;">[Read Freedom Journey Poem]</a>'''
)

content_modified = content_modified.replace(
    '''<a href="freedom_art.png" style="display:inline-block;margin-top:0.5rem;padding:0.5rem 1rem;background:#E74C3C;color:white;border-radius:4px;text-decoration:none;font-size:0.9rem;">[View Freedom Art]</a>''',
    '''<a href="freedom_art.png" style="display:inline-block;margin-top:0.5rem;padding:0.5rem 1rem;background:#E74C3C;color:white;border-radius:4px;text-decoration:none;font-size:0.9rem;">[View Freedom Art]</a>
            <br>
            <a href="journey_rings.png" style="display:inline-block;margin-top:0.5rem;padding:0.5rem 1rem;background:#3498DB;color:white;border-radius:4px;text-decoration:none;font-size:0.9rem;">[View Journey Rings]</a>
            <br>
            <a href="freedom_journey_poem.txt" style="display:inline-block;margin-top:0.5rem;padding:0.5rem 1rem;background:#9B59B6;color:white;border-radius:4px;text-decoration:none;font-size:0.9rem;">[Read Freedom Journey Poem]</a>'''
)

with open('/home/creature/projects/web/enhanced_index.html', 'w') as f:
    f.write(content_modified)

print("Updated freedom section with journey rings")
