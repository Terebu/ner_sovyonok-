# -*- coding: utf-8 -*-
# Optional 6O video graph (partial 4/20 real bridge directions): validated WebM VP9 side-mask. Original sprites remain available.
default ns_video_sixo_state = None
default ns_video_sixo_view = None
default ns_video_sixo_transition_armed = False
default ns_video_sixo_queue = None
init 103 python:
    import sys as ns_video_sys
    ns_video_builtin = __import__("builtins" if ns_video_sys.version_info[0] >= 3 else "__builtin__")
    try:
        ns_video_text_types = (ns_video_builtin.basestring,)
    except AttributeError:
        ns_video_text_types = (ns_video_builtin.str,)
    ns_video_sixo_states = {'pioneer_happy_happy': ('pioneer_happy_happy', 'video_sprites/sixo/pioneer_happy_happy_poster.webp', 'video_sprites/sixo/pioneer_happy_happy_loop.webm'), 'pioneer_idle_neutral': ('pioneer_idle_neutral', 'video_sprites/sixo/pioneer_idle_neutral_poster.webp', 'video_sprites/sixo/pioneer_idle_neutral_loop.webm'), 'pioneer_idle_surprised': ('pioneer_idle_surprised', 'video_sprites/sixo/pioneer_idle_surprised_poster.webp', 'video_sprites/sixo/pioneer_idle_surprised_loop.webm'), 'pioneer_idle_happy': ('pioneer_idle_happy', 'video_sprites/sixo/pioneer_idle_happy_poster.webp', 'video_sprites/sixo/pioneer_idle_happy_loop.webm'), 'pioneer_idle_curious': ('pioneer_idle_curious', 'video_sprites/sixo/pioneer_idle_curious_poster.webp', 'video_sprites/sixo/pioneer_idle_curious_loop.webm'), 'pioneer_excited_delighted': ('pioneer_excited_delighted', 'video_sprites/sixo/pioneer_excited_delighted_poster.webp', 'video_sprites/sixo/pioneer_excited_delighted_loop.webm'), 'automata_shy_upset': ('automata_shy_upset', 'video_sprites/sixo/automata_shy_upset_poster.webp', 'video_sprites/sixo/automata_shy_upset_loop.webm'), 'automata_idle_neutral': ('automata_idle_neutral', 'video_sprites/sixo/automata_idle_neutral_poster.webp', 'video_sprites/sixo/automata_idle_neutral_loop.webm'), 'pioneer_shy_upset': ('pioneer_shy_upset', 'video_sprites/sixo/pioneer_shy_upset_poster.webp', 'video_sprites/sixo/pioneer_shy_upset_loop.webm')}
    ns_video_sixo_edges = {('pioneer_happy_happy', 'pioneer_idle_happy'): ('pioneer_happy_happy__to__pioneer_idle_happy', 'video_sprites/sixo/pioneer_happy_happy__to__pioneer_idle_happy.webm', 6.333333333333333, 'video_sprites/sixo/pioneer_happy_happy_poster.webp', 'video_sprites/sixo/pioneer_idle_happy_poster.webp', 'pioneer_idle_happy', 'video_sprites/sixo/pioneer_idle_happy_loop.webm'), ('pioneer_idle_happy', 'pioneer_happy_happy'): ('pioneer_idle_happy__to__pioneer_happy_happy', 'video_sprites/sixo/pioneer_idle_happy__to__pioneer_happy_happy.webm', 6.333333333333333, 'video_sprites/sixo/pioneer_idle_happy_poster.webp', 'video_sprites/sixo/pioneer_happy_happy_poster.webp', 'pioneer_happy_happy', 'video_sprites/sixo/pioneer_happy_happy_loop.webm'), ('pioneer_idle_neutral', 'pioneer_happy_happy'): ('pioneer_idle_neutral__to__pioneer_happy_happy', 'video_sprites/sixo/pioneer_idle_neutral__to__pioneer_happy_happy.webm', 8.416666666666666, 'video_sprites/sixo/pioneer_idle_neutral_poster.webp', 'video_sprites/sixo/pioneer_happy_happy_poster.webp', 'pioneer_happy_happy', 'video_sprites/sixo/pioneer_happy_happy_loop.webm'), ('pioneer_happy_happy', 'pioneer_idle_neutral'): ('pioneer_happy_happy__to__pioneer_idle_neutral', 'video_sprites/sixo/pioneer_happy_happy__to__pioneer_idle_neutral.webm', 8.416666666666666, 'video_sprites/sixo/pioneer_happy_happy_poster.webp', 'video_sprites/sixo/pioneer_idle_neutral_poster.webp', 'pioneer_idle_neutral', 'video_sprites/sixo/pioneer_idle_neutral_loop.webm')}
    ns_video_sixo_movies = {}
    ns_video_sixo_stills = {}
    ns_video_sixo_channels = {}
    def ns_video_sixo_still(path):
        if path not in ns_video_sixo_stills:
            ns_video_sixo_stills[path] = Transform(ns_asset_root + path, xysize=(945,1680))
        return ns_video_sixo_stills[path]
    def ns_video_sixo_movie(key, path, start, end, loop):
        if key not in ns_video_sixo_movies:
            channel = "ns_vid_sixo_" + key
            renpy.music.register_channel(channel, mixer="sfx", loop=False, movie=True)
            ns_video_sixo_channels[key] = channel
            ns_video_sixo_movies[key] = Transform(Movie(size=None, play=ns_asset_root + path, side_mask=True, channel=channel, loop=loop, start_image=ns_video_sixo_still(start), image=ns_video_sixo_still(end)), xysize=(945,1680))
        return ns_video_sixo_movies[key]
    ns_video_sixo_safe_states = {}
    ns_video_sixo_safe_edges = {}
    for ns_vid_state, ns_vid_info in ns_video_sixo_states.items():
        ns_vid_key, ns_vid_still, ns_vid_file = ns_vid_info
        if renpy.loadable(ns_asset_root + ns_vid_still) and renpy.loadable(ns_asset_root + ns_vid_file):
            ns_video_sixo_safe_states[ns_vid_state] = (ns_video_sixo_still(ns_vid_still), ns_video_sixo_movie(ns_vid_key, ns_vid_file, ns_vid_still, ns_vid_still, True))
    for ns_vid_edge, ns_vid_info in ns_video_sixo_edges.items():
        ns_vid_key, ns_vid_file, ns_vid_duration, ns_vid_start, ns_vid_end, ns_vid_loopkey, ns_vid_loopfile = ns_vid_info
        if ns_vid_edge[0] in ns_video_sixo_safe_states and ns_vid_edge[1] in ns_video_sixo_safe_states and ns_video_builtin.all(renpy.loadable(ns_asset_root + p) for p in (ns_vid_file, ns_vid_start, ns_vid_end, ns_vid_loopfile)):
            ns_video_sixo_safe_edges[ns_vid_edge] = (ns_video_sixo_movie(ns_vid_key, ns_vid_file, ns_vid_start, ns_vid_end, False), ns_vid_duration, ns_video_sixo_movie(ns_vid_loopkey, ns_vid_loopfile, ns_vid_end, ns_vid_end, True))
    def ns_video_sixo_choose(st, at, old, target):
        static, loop = ns_video_sixo_safe_states[target]
        if persistent.ns_sprite_reduce_fx:
            store.ns_video_sixo_transition_armed = False
            native = renpy.get_registered_image(("ns_ed_sixo",target))
            return (native if native is not None else static), .10
        if not ns_video_transitions_enabled():
            store.ns_video_sixo_transition_armed = False
            return loop, .10
        edge = ns_video_sixo_safe_edges.get((old,target)) if store.ns_video_sixo_transition_armed else None
        if edge is not None:
            if st < edge[1]:
                return edge[0], ns_video_builtin.min(.08, edge[1] - st)
            return edge[2], .10
        return loop, .10
    # Keep one active movie until its natural endpoint; coalesce rapid requests.
    # Queue is a rollback-safe tuple: (settled, destination, phase, phase_start, last_at).
    def ns_video_sixo_queued_choose(st, at):
        desired = store.ns_video_sixo_state
        if desired not in ns_video_sixo_safe_states:
            return Solid((0,0,0,0)), .10
        static, loop = ns_video_sixo_safe_states[desired]
        if ns_video_builtin.getattr(renpy, 'predicting', lambda: False)():
            return loop, .10
        at = renpy.display.core.get_time()
        if persistent.ns_sprite_reduce_fx:
            store.ns_video_sixo_queue = (desired, None, 'idle', at, at)
            store.ns_video_sixo_transition_armed = False
            native = renpy.get_registered_image(('ns_ed_sixo',desired))
            return (native if native is not None else static), .10
        if not ns_video_transitions_enabled():
            store.ns_video_sixo_queue = (desired, None, 'idle', at, at)
            store.ns_video_sixo_transition_armed = False
            return loop, .10
        q = store.ns_video_sixo_queue
        if q is None:
            q = (desired, None, 'idle', at, at)
        settled, destination, phase, start, last = q
        if start is None:
            start = at
        if last is not None and at + .10 < last:
            # A show can reset the local animation clock once while preserving the visible object. Preserve elapsed phase time.
            start = at - ns_video_builtin.max(0.0, last-start)
        if phase == 'edge':
            edge = ns_video_sixo_safe_edges.get((settled,destination))
            if edge is not None and at - start < edge[1]:
                store.ns_video_sixo_queue = (settled,destination,phase,start,at)
                return edge[0], ns_video_builtin.min(.08, edge[1] - (at-start))
            settled, destination, phase, start = destination, None, 'settle', at
        if settled not in ns_video_sixo_safe_states:
            settled, destination, phase, start = desired, None, 'idle', at
        if phase == 'settle' and at-start < .30:
            store.ns_video_sixo_queue = (settled,None,phase,start,at)
            return ns_video_sixo_safe_states[settled][1], .05
        if settled != desired:
            next_state = desired
            edge = ns_video_sixo_safe_edges.get((settled,next_state))
            if edge is None:
                # A coalesced request may not have a direct scripted edge. Use a real idle bridge only if both legs exist.
                for hub in ():
                    if hub != settled and hub != desired and (settled,hub) in ns_video_sixo_safe_edges and (hub,desired) in ns_video_sixo_safe_edges:
                        next_state = hub
                        edge = ns_video_sixo_safe_edges[(settled,hub)]
                        break
            if edge is not None:
                store.ns_video_sixo_queue = (settled,next_state,'edge',at,at)
                return edge[0], .08
            settled = desired
        store.ns_video_sixo_queue = (settled,None,'idle',at,at)
        return ns_video_sixo_safe_states[settled][1], .10
    ns_video_sixo_upstream_show = config.show
    def ns_video_sixo_story_show(name, *args, **kwargs):
        what = kwargs.get("what")
        if ns_video_builtin.isinstance(what, ns_video_text_types):
            parts = what.split()
        elif ns_video_builtin.isinstance(name, ns_video_text_types):
            parts = name.split()
        else:
            parts = ns_video_builtin.list(name)
        ref_name = ns_video_builtin.getattr(what, "name", None)
        if ns_video_builtin.isinstance(ref_name, (ns_video_builtin.tuple,ns_video_builtin.list)) and ns_video_builtin.len(ref_name)>1 and ref_name[0] == "ns_ed_sixo":
            parts = ns_video_builtin.list(ref_name)
        tag = kwargs.get("tag") or (parts[0] if parts else None)
        layer = kwargs.get("layer")
        if tag != "ns_d1_sixo" or layer not in (None,"master"):
            return ns_video_sixo_upstream_show(name, *args, **kwargs)
        visible = ns_video_builtin.bool(renpy.showing(tag))
        old = store.ns_video_sixo_state if visible else None
        if not parts or parts[0] != "ns_ed_sixo":
            store.ns_video_sixo_state = None
            store.ns_video_sixo_view = None
            store.ns_video_sixo_queue = None
            return ns_video_sixo_upstream_show(name,*args,**kwargs)
        if ns_video_builtin.len(parts) > 1:
            target = parts[1]
        elif old is not None:
            target = old
        else:
            return ns_video_sixo_upstream_show(name,*args,**kwargs)
        if target not in ns_video_sixo_safe_states:
            store.ns_video_sixo_state = target
            store.ns_video_sixo_view = None
            store.ns_video_sixo_queue = None
            return ns_video_sixo_upstream_show(name,*args,**kwargs)
        if visible and store.ns_video_sixo_view is not None and store.ns_video_sixo_queue is not None:
            view = store.ns_video_sixo_view
        else:
            store.ns_video_sixo_transition_armed = (not persistent.ns_sprite_reduce_fx and ns_video_transitions_enabled())
            store.ns_video_sixo_queue = (target,None,'idle',None,None)
            view = DynamicDisplayable(ns_video_sixo_queued_choose)
        store.ns_video_sixo_state = target
        store.ns_video_sixo_view = view
        kwargs["what"] = view
        return ns_video_sixo_upstream_show(("ns_ed_sixo",target), *args, **kwargs)
    ns_graphics_sprite_animation_available = ns_graphics_sprite_animation_available or ns_video_builtin.bool(ns_video_sixo_safe_states)
    ns_graphics_video_transitions_available = ns_graphics_video_transitions_available or ns_video_builtin.bool(ns_video_sixo_safe_edges)
    config.show = ns_video_sixo_story_show
