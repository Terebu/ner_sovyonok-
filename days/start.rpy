# -*- coding: utf-8 -*-
label ns_v611_start:
    $ nier_enter_interface()
    window hide
    scene black
    $ renpy.with_statement(Dissolve(.75), always=True)
    $ ns_reset_story()
    jump ns_edition_start


