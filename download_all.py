import os
import urllib.request
import urllib.error

# Setup assets to download
ASSETS = {
    # Main JS
    "js/App3D-f554a111.js": "https://www.igloo.inc/assets/App3D-f554a111.js",
    
    # Basis
    "assets/libs/basis/basis_transcoder.js": "https://www.igloo.inc/assets/libs/basis/basis_transcoder.js",
    "assets/libs/basis/basis_transcoder.wasm": "https://www.igloo.inc/assets/libs/basis/basis_transcoder.wasm",
    
    # Draco
    "assets/libs/draco/draco_decoder.js": "https://www.igloo.inc/assets/libs/draco/draco_decoder.js",
    "assets/libs/draco/draco_wasm_wrapper.js": "https://www.igloo.inc/assets/libs/draco/draco_wasm_wrapper.js",
    "assets/libs/draco/draco_decoder.wasm": "https://www.igloo.inc/assets/libs/draco/draco_decoder.wasm",
    
    # Workers
    "assets/bitmapworker-046527f8.js": "https://www.igloo.inc/assets/bitmapworker-046527f8.js",
    "assets/exrworker-41cbee65.js": "https://www.igloo.inc/assets/exrworker-41cbee65.js",
    "assets/msdfworker-ac346fa7.js": "https://www.igloo.inc/assets/msdfworker-ac346fa7.js",
    "assets/audioworker-036a09db.js": "https://www.igloo.inc/assets/audioworker-036a09db.js",
    
    # Images/Env
    "assets/images/cubes_env.exr": "https://www.igloo.inc/assets/images/cubes_env.exr",
    "assets/images/perlin-datatexture.png": "https://www.igloo.inc/assets/images/perlin-datatexture.png",
    "assets/images/uv/uvchecker-srgb.png": "https://www.igloo.inc/assets/images/uv/uvchecker-srgb.png",
    "assets/images/uv/uvchecker-srgb.ktx2": "https://www.igloo.inc/assets/images/uv/uvchecker-srgb.ktx2",
    
    # Shattered Ring & More KTX2
    "assets/images/shattered_ring2_ao.ktx2": "https://www.igloo.inc/assets/images/shattered_ring2_ao.ktx2",
    "assets/images/shattered_ring2_color.ktx2": "https://www.igloo.inc/assets/images/shattered_ring2_color.ktx2",
    "assets/images/shattered_ring_color.ktx2": "https://www.igloo.inc/assets/images/shattered_ring_color.ktx2",
    "assets/images/shattered_ring_ao.ktx2": "https://www.igloo.inc/assets/images/shattered_ring_ao.ktx2",
    "assets/images/mosaic.ktx2": "https://www.igloo.inc/assets/images/mosaic.ktx2",
    "assets/images/shapes_blurred.ktx2": "https://www.igloo.inc/assets/images/shapes_blurred.ktx2",
    "assets/images/floor_color.ktx2": "https://www.igloo.inc/assets/images/floor_color.ktx2",
    "assets/images/caustics.ktx2": "https://www.igloo.inc/assets/images/caustics.ktx2",
    "assets/images/scroll-datatexture.ktx2": "https://www.igloo.inc/assets/images/scroll-datatexture.ktx2",
    "assets/images/frost-datatexture.ktx2": "https://www.igloo.inc/assets/images/frost-datatexture.ktx2",
    "assets/images/noises/blue-8-128-rgb.ktx2": "https://www.igloo.inc/assets/images/noises/blue-8-128-rgb.ktx2",
    "assets/images/ui/logo-datatexture.ktx2": "https://www.igloo.inc/assets/images/ui/logo-datatexture.ktx2",
    "assets/images/ui/sound-datatexture.ktx2": "https://www.igloo.inc/assets/images/ui/sound-datatexture.ktx2",
    "assets/images/ui/close-datatexture.ktx2": "https://www.igloo.inc/assets/images/ui/close-datatexture.ktx2",
    "assets/images/ui/arrow-datatexture.ktx2": "https://www.igloo.inc/assets/images/ui/arrow-datatexture.ktx2",
    "assets/images/ui/visit-datatexture.ktx2": "https://www.igloo.inc/assets/images/ui/visit-datatexture.ktx2",
    "assets/images/wind_noise.ktx2": "https://www.igloo.inc/assets/images/wind_noise.ktx2",
    "assets/images/perlin-datatexture.ktx2": "https://www.igloo.inc/assets/images/perlin-datatexture.ktx2",
    "assets/images/clouds_noise.ktx2": "https://www.igloo.inc/assets/images/clouds_noise.ktx2",
    "assets/images/bokeh.ktx2": "https://www.igloo.inc/assets/images/bokeh.ktx2",
    "assets/images/numbers-datatexture.ktx2": "https://www.igloo.inc/assets/images/numbers-datatexture.ktx2",
    
    # Geometries
    "assets/geometries/cubes/background_shapes.drc": "https://www.igloo.inc/assets/geometries/cubes/background_shapes.drc",
    "assets/geometries/cubes/cube1.drc": "https://www.igloo.inc/assets/geometries/cubes/cube1.drc",
    "assets/geometries/cubes/cube2.drc": "https://www.igloo.inc/assets/geometries/cubes/cube2.drc",
    "assets/geometries/cubes/cube3.drc": "https://www.igloo.inc/assets/geometries/cubes/cube3.drc",
    "assets/geometries/shattered_ring.drc": "https://www.igloo.inc/assets/geometries/shattered_ring.drc",
    "assets/geometries/mountain.drc": "https://www.igloo.inc/assets/geometries/mountain.drc",
    "assets/geometries/ground.drc": "https://www.igloo.inc/assets/geometries/ground.drc",
    "assets/geometries/igloo/igloo_cage.drc": "https://www.igloo.inc/assets/geometries/igloo/igloo_cage.drc",
    "assets/geometries/igloo/igloo_outline.drc": "https://www.igloo.inc/assets/geometries/igloo/igloo_outline.drc",
    "assets/geometries/igloo.drc": "https://www.igloo.inc/assets/geometries/igloo.drc",
    "assets/geometries/igloo/patch.drc": "https://www.igloo.inc/assets/geometries/igloo/patch.drc",
    "assets/geometries/intro_particles.drc": "https://www.igloo.inc/assets/geometries/intro_particles.drc",
    "assets/geometries/blurrytext.drc": "https://www.igloo.inc/assets/geometries/blurrytext.drc",
    "assets/geometries/shattered_ring2.drc": "https://www.igloo.inc/assets/geometries/shattered_ring2.drc",
    "assets/geometries/pudgy.drc": "https://www.igloo.inc/assets/geometries/pudgy.drc",
    "assets/geometries/ceilingsmoke.drc": "https://www.igloo.inc/assets/geometries/ceilingsmoke.drc",
    "assets/geometries/shattered_ring_smoke.drc": "https://www.igloo.inc/assets/geometries/shattered_ring_smoke.drc",
    "assets/geometries/smoke_trail.drc": "https://www.igloo.inc/assets/geometries/smoke_trail.drc",
    "assets/geometries/blurrytext_cylinder.drc": "https://www.igloo.inc/assets/geometries/blurrytext_cylinder.drc",
    "assets/geometries/floor.drc": "https://www.igloo.inc/assets/geometries/floor.drc",
    "assets/geometries/overpass_logo.drc": "https://www.igloo.inc/assets/geometries/overpass_logo.drc",
    "assets/geometries/abstractlogo.drc": "https://www.igloo.inc/assets/geometries/abstractlogo.drc",
    
    # Cubes
    "assets/images/cubes/cube1_roughness.ktx2": "https://www.igloo.inc/assets/images/cubes/cube1_roughness.ktx2",
    "assets/images/cubes/cube1_normal.ktx2": "https://www.igloo.inc/assets/images/cubes/cube1_normal.ktx2",
    "assets/images/cubes/cube2_roughness.ktx2": "https://www.igloo.inc/assets/images/cubes/cube2_roughness.ktx2",
    "assets/images/cubes/cube2_normal.ktx2": "https://www.igloo.inc/assets/images/cubes/cube2_normal.ktx2",
    "assets/images/cubes/cube3_roughness.ktx2": "https://www.igloo.inc/assets/images/cubes/cube3_roughness.ktx2",
    "assets/images/cubes/cube3_normal.ktx2": "https://www.igloo.inc/assets/images/cubes/cube3_normal.ktx2",
    "assets/images/cubes/pudgy_color.ktx2": "https://www.igloo.inc/assets/images/cubes/pudgy_color.ktx2",
    "assets/images/pudgy_dark_color.ktx2": "https://www.igloo.inc/assets/images/pudgy_dark_color.ktx2",
    "assets/images/cubes/overpass_logo_color.ktx2": "https://www.igloo.inc/assets/images/cubes/overpass_logo_color.ktx2",
    "assets/images/overpass_logo_dark_color.ktx2": "https://www.igloo.inc/assets/images/overpass_logo_dark_color.ktx2",
    "assets/images/cubes/abstractlogo_color.ktx2": "https://www.igloo.inc/assets/images/cubes/abstractlogo_color.ktx2",
    "assets/images/abstractlogo_dark_color.ktx2": "https://www.igloo.inc/assets/images/abstractlogo_dark_color.ktx2",
    "assets/images/cubes/dot_pattern.ktx2": "https://www.igloo.inc/assets/images/cubes/dot_pattern.ktx2",
    "assets/images/cubes/blurrytext_atlas.ktx2": "https://www.igloo.inc/assets/images/cubes/blurrytext_atlas.ktx2",
    "assets/images/cubes/advect.png": "https://www.igloo.inc/assets/images/cubes/advect.png",
    "assets/images/cubes/bg.png": "https://www.igloo.inc/assets/images/cubes/bg.png",
    "assets/images/cubes/cube_scene.ktx2": "https://www.igloo.inc/assets/images/cubes/cube_scene.ktx2",
    
    # Volumes
    "assets/images/volumes/peachesbody_64.ktx2": "https://www.igloo.inc/assets/images/volumes/peachesbody_64.ktx2",
    "assets/images/volumes/x_64.ktx2": "https://www.igloo.inc/assets/images/volumes/x_64.ktx2",
    "assets/images/volumes/medium_32.ktx2": "https://www.igloo.inc/assets/images/volumes/medium_32.ktx2",
    
    # Igloo folder
    "assets/images/igloo/ground_color.ktx2": "https://www.igloo.inc/assets/images/igloo/ground_color.ktx2",
    "assets/images/igloo/ground_glow.ktx2": "https://www.igloo.inc/assets/images/igloo/ground_glow.ktx2",
    "assets/images/igloo/ground_sansigloo_color.ktx2": "https://www.igloo.inc/assets/images/igloo/ground_sansigloo_color.ktx2",
    "assets/images/igloo/igloo_color.ktx2": "https://www.igloo.inc/assets/images/igloo/igloo_color.ktx2",
    "assets/images/igloo/igloo_exploded_color.ktx2": "https://www.igloo.inc/assets/images/igloo/igloo_exploded_color.ktx2",
    "assets/images/igloo/numbers.ktx2": "https://www.igloo.inc/assets/images/igloo/numbers.ktx2",
    "assets/images/igloo/triangles_tiling.ktx2": "https://www.igloo.inc/assets/images/igloo/triangles_tiling.ktx2",
    "assets/images/igloo/igloo_scene.ktx2": "https://www.igloo.inc/assets/images/igloo/igloo_scene.ktx2",
    "assets/images/igloo/mountain_color.ktx2": "https://www.igloo.inc/assets/images/igloo/mountain_color.ktx2",

    # Fonts
    "assets/IBMPlexMono-Medium-897c8c30.woff2": "https://www.igloo.inc/assets/IBMPlexMono-Medium-897c8c30.woff2",
    "assets/IBMPlexMono-Medium-1e253194.woff": "https://www.igloo.inc/assets/IBMPlexMono-Medium-1e253194.woff",
    "assets/IBMPlexMono-Regular-d3034935.woff2": "https://www.igloo.inc/assets/IBMPlexMono-Regular-d3034935.woff2",
    "assets/IBMPlexMono-Regular-419d45f6.woff": "https://www.igloo.inc/assets/IBMPlexMono-Regular-419d45f6.woff",
    "assets/fonts/IBMPlexMono-Medium.json": "https://www.igloo.inc/assets/fonts/IBMPlexMono-Medium.json",
    "assets/fonts/IBMPlexMono-Medium-datatexture.ktx2": "https://www.igloo.inc/assets/fonts/IBMPlexMono-Medium-datatexture.ktx2",
    
    # Audio
    "assets/audio/music-highq.ogg": "https://www.igloo.inc/assets/audio/music-highq.ogg",
    "assets/audio/room.ogg": "https://www.igloo.inc/assets/audio/room.ogg",
    "assets/audio/wind.ogg": "https://www.igloo.inc/assets/audio/wind.ogg",
    "assets/audio/igloo.ogg": "https://www.igloo.inc/assets/audio/igloo.ogg",
    "assets/audio/beeps.ogg": "https://www.igloo.inc/assets/audio/beeps.ogg",
    "assets/audio/beeps2.ogg": "https://www.igloo.inc/assets/audio/beeps2.ogg",
    "assets/audio/beeps3.ogg": "https://www.igloo.inc/assets/audio/beeps3.ogg",
    "assets/audio/click-project.ogg": "https://www.igloo.inc/assets/audio/click-project.ogg",
    "assets/audio/enter-project.ogg": "https://www.igloo.inc/assets/audio/enter-project.ogg",
    "assets/audio/leave-project.ogg": "https://www.igloo.inc/assets/audio/leave-project.ogg",
    "assets/audio/shard.ogg": "https://www.igloo.inc/assets/audio/shard.ogg",
    "assets/audio/project-text.ogg": "https://www.igloo.inc/assets/audio/project-text.ogg",
    "assets/audio/circles.ogg": "https://www.igloo.inc/assets/audio/circles.ogg",
    "assets/audio/particles.ogg": "https://www.igloo.inc/assets/audio/particles.ogg",
    "assets/audio/logo.ogg": "https://www.igloo.inc/assets/audio/logo.ogg",
    "assets/audio/ui-long.ogg": "https://www.igloo.inc/assets/audio/ui-long.ogg",
    "assets/audio/ui-short.ogg": "https://www.igloo.inc/assets/audio/ui-short.ogg",
    "assets/audio/manifesto.ogg": "https://www.igloo.inc/assets/audio/manifesto.ogg",
}

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def download_file(url, dest_path):
    print(f"Downloading {url} -> {dest_path} ...")
    req = urllib.request.Request(url, headers=headers)
    try:
        # Create directories if not exists
        os.makedirs(os.path.dirname(dest_path), exist_ok=True)
        with urllib.request.urlopen(req) as response:
            with open(dest_path, "wb") as out_file:
                out_file.write(response.read())
        print(f"Success: {dest_path}")
        return True
    except urllib.error.HTTPError as e:
        print(f"HTTP Error {e.code} for {url}")
        return False
    except Exception as e:
        print(f"Error: {e} for {url}")
        return False

if __name__ == "__main__":
    base_dir = r"d:\igloo-inc"
    success_count = 0
    fail_count = 0
    for rel_path, url in ASSETS.items():
        dest = os.path.join(base_dir, rel_path)
        if os.path.exists(dest):
            success_count += 1
            continue
        if download_file(url, dest):
            success_count += 1
        else:
            fail_count += 1
            
    print(f"\nFinished download. Success: {success_count}, Fail: {fail_count}")
