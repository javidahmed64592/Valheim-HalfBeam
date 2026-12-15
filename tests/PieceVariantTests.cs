using System.IO;
using System.Linq;

using HalfBeam.Pieces;

using Newtonsoft.Json.Linq;

using Xunit;

namespace HalfBeam.Tests;

public class PieceVariantTests
{
    [Fact]
    public void EveryPieceHasItsOwnNameAndEnglishText()
    {
        using StreamReader reader = new(typeof(PieceVariantRegistry).Assembly.GetManifestResourceStream("HalfBeam.Translations.English.json"));
        JObject english = JObject.Parse(reader.ReadToEnd());

        Assert.Equal(PieceVariantRegistry.All.Count, PieceVariantRegistry.All.Select(piece => piece.NewPrefabName).Distinct().Count());
        Assert.Equal(PieceVariantRegistry.All.Count, PieceVariantRegistry.All.Select(piece => piece.DisplayName).Distinct().Count());
        Assert.All(PieceVariantRegistry.All, piece =>
        {
            _ = Assert.Contains(piece.DisplayName.TrimStart('$'), english);
            _ = Assert.Contains(piece.Description.TrimStart('$'), english);
        });
    }

    [Fact]
    public void NoPieceIsLongerOrCostsMoreThanItsSource()
    {
        Assert.All(PieceVariantRegistry.All, piece =>
        {
            Assert.InRange(piece.LengthScale, 0.01f, 1f);
            Assert.InRange(piece.CostRatio, 0.01f, 1f);
        });
    }

    [Fact]
    public void CutsAndKeptSpansAreTheRightWayRound()
    {
        Assert.All(PieceVariantRegistry.All, piece =>
        {
            Assert.True(piece.Cut == null || piece.Cut.Length > 0f, piece.NewPrefabName);
            Assert.True(piece.Cut == null || piece.Cut.Scale is > 0f and <= 1f, piece.NewPrefabName);
            Assert.True(piece.Keep == null || piece.Keep.Length > 0f, piece.NewPrefabName);
            Assert.False(piece.Cut != null && piece.Keep != null, piece.NewPrefabName + " has both a cut and a kept span");
        });
    }
}
