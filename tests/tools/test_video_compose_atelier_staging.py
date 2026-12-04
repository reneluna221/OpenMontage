from tools.video.video_compose import VideoCompose


def test_nested_atelier_entry_keeps_shared_components(tmp_path):
    composer = tmp_path / "remotion-composer"
    project = tmp_path / "projects" / "hawaii-004"
    entry = project / "full" / "documentary.tsx"
    entry.parent.mkdir(parents=True)
    entry.write_text('import "../local_fonts";\n', encoding="utf-8")
    (project / "local_fonts.ts").write_text("export {};\n", encoding="utf-8")

    staged = VideoCompose()._stage_atelier_project(entry, composer)

    assert staged == composer / "projects" / "hawaii-004" / "full" / "documentary.tsx"
    assert staged.read_text(encoding="utf-8") == entry.read_text(encoding="utf-8")
    assert (staged.parent.parent / "local_fonts.ts").is_file()
