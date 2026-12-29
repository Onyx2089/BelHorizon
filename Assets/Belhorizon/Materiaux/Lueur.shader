// Lumière dans l'air : cônes des lampes, étoiles, halos. S'ajoute à l'image, sans brouillard ni ombre.
// Couleur des sommets : rgb = teinte, a = force. uv.x : décalage du scintillement. uv.y : sa force.
Shader "Belhorizon/Lueur"
{
    Properties { _Vitesse ("Vitesse du scintillement", Float) = 1.3 }
    SubShader
    {
        Tags { "RenderPipeline" = "UniversalPipeline" "Queue" = "Transparent" "RenderType" = "Transparent" }
        Pass
        {
            Cull Off
            ZWrite Off
            Blend One One

            HLSLPROGRAM
            #pragma vertex Sommet
            #pragma fragment Pixel
            #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"

            CBUFFER_START(UnityPerMaterial)
            float _Vitesse;
            CBUFFER_END
            struct Entree { float3 position : POSITION; float3 normale : NORMAL; float2 uv : TEXCOORD0; half4 couleur : COLOR; };
            struct Sortie { float4 position : SV_POSITION; half3 couleur : COLOR; float3 normale : TEXCOORD0; float3 vue : TEXCOORD1; };

            Sortie Sommet(Entree e)
            {
                Sortie s;
                s.position = TransformObjectToHClip(e.position);
                float vague = 0.5 + 0.5 * sin(_Time.y * _Vitesse * (0.6 + frac(e.uv.x * 7.31)) + e.uv.x * 6.2832);
                s.couleur = e.couleur.rgb * e.couleur.a * (1 - e.uv.y * vague);
                s.normale = TransformObjectToWorldDir(e.normale, false);
                s.vue = GetWorldSpaceViewDir(TransformObjectToWorld(e.position));
                return s;
            }

            // Les bords d'un cône s'effacent. Sans normale (les étoiles), rien ne change.
            half4 Pixel(Sortie s) : SV_Target
            {
                float n = length(s.normale);
                float bord = n < 0.1 ? 1 : pow(saturate(abs(dot(s.normale / n, normalize(s.vue)))), 2.2);
                return half4(s.couleur * bord, 0);
            }
            ENDHLSL
        }
    }
}
