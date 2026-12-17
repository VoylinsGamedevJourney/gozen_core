from pathlib import Path

LIBS_ROOT_DIR = Path(__file__).parent.resolve()

# FFmpeg
FFMPEG_SOURCE_DIR: Path = LIBS_ROOT_DIR / "ffmpeg_src"


def get_ffmpeg_install_dir(target_platform: str, target_arch: str) -> Path:
    return LIBS_ROOT_DIR / "bin" / f"{target_platform}_{target_arch}"


def get_lib_dir(install_dir: Path) -> Path:
    assert install_dir.exists(), f"Install directory {install_dir} does not exist"
    libdir = next((d for d in install_dir.glob("lib*/")), None)
    if libdir is None:
        raise FileNotFoundError(f"Could not find lib directory in {install_dir}")

    return libdir


# FFmpeg dependencies
X264_SOURCE_DIR = LIBS_ROOT_DIR / "x264_src"

DAV1D_SOURCE_DIR = LIBS_ROOT_DIR / "dav1d_src"
DAV1D_BUILD_DIR = DAV1D_SOURCE_DIR / "build"

SVT_AV1_SOURCE_DIR = LIBS_ROOT_DIR / "svtav1_src"
SVT_AV1_BUILD_DIR = SVT_AV1_SOURCE_DIR / "Build"

VPX_SOURCE_DIR = LIBS_ROOT_DIR / "vpx_src"

OPUS_SOURCE_DIR = LIBS_ROOT_DIR / "opus_src"

OGG_SOURCE_DIR = LIBS_ROOT_DIR / "ogg_src"

VORBIS_SOURCE_DIR = LIBS_ROOT_DIR / "vorbis_src"

MP3LAME_SOURCE_DIR = LIBS_ROOT_DIR / "mp3lame_src"
