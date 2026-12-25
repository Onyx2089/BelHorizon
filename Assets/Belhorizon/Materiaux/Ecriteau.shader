// Texte posé dans le décor : caché par les murs, contrairement au texte 3D de base.
Shader "Belhorizon/Ecriteau"
{
    Properties { _MainTex ("Police", 2D) = "white" {} }
    SubShader
    {
        Tags { "RenderPipeline" = "UniversalPipeline" "Queue" = "Transparent" "RenderType" = "Transparent" }
        Pass
        {
            Cull Back
            ZWrite Off
            Blend SrcAlpha OneMinusSrcAlpha

            HLSLPROGRAM
            #pragma vertex Sommet
            #pragma fragment Pixel
            #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"

            TEXTURE2D(_MainTex); SAMPLER(sampler_MainTex);
            struct Entree { float3 position : POSITION; float2 uv : TEXCOORD0; half4 couleur : COLOR; };
            struct Sortie { float4 position : SV_POSITION; float2 uv : TEXCOORD0; half4 couleur : COLOR; };

            Sortie Sommet(Entree e)
            {
                Sortie s;
                s.position = TransformObjectToHClip(e.position);
                s.uv = e.uv;
                s.couleur = e.couleur;
                return s;
            }

            half4 Pixel(Sortie s) : SV_Target
            {
                return half4(s.couleur.rgb, s.couleur.a * SAMPLE_TEXTURE2D(_MainTex, sampler_MainTex, s.uv).a);
            }
            ENDHLSL
        }
    }
}
