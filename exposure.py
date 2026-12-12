class CharacterExposure:
    """Hold actor and matte together; composite over the current clean plate."""

    CATEGORY = "drama/animation"
    FUNCTION = "compose"
    RETURN_TYPES = ("IMAGE",)
    DESCRIPTION = "Hold only the actor on twos in a frame range. 指定帧段只让角色一拍二。"

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {
            "foreground": ("IMAGE",),
            "opacity_white_is_actor": ("MASK",),
            "clean_background": ("IMAGE",),
            "first": ("INT", {"default": 0, "min": 0}),
            "last_inclusive": ("INT", {"default": 119, "min": 0}),
        }}

    def compose(self, foreground, opacity_white_is_actor, clean_background, first, last_inclusive):
        import torch

        n, h, w, _ = foreground.shape
        if (clean_background.shape[0] not in (1, n)
            or clean_background.shape[1:] != foreground.shape[1:]
            or tuple(opacity_white_is_actor.shape) != (n, h, w)
            or not 0 <= first < n or last_inclusive < first):
            raise ValueError("Check frame range, mask and plate dimensions. 请核对帧段、遮罩和净板尺寸。")
        t = torch.arange(n, device=foreground.device)
        inside = (t >= first) & (t <= last_inclusive)
        k = torch.where(inside, t - (t - first) % 2, t)
        fg = foreground.index_select(0, k)
        alpha = opacity_white_is_actor.to(fg).index_select(0, k).unsqueeze(-1).clamp(0, 1)
        return (fg * alpha + clean_background.to(fg) * (1 - alpha),)
